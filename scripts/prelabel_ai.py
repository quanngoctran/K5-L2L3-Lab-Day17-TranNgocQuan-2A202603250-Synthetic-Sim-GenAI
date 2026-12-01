"""Audit original AI images and generate reviewable YOLO prelabels (no training).

Install optional inference dependencies in .venv: torch, torchvision, ultralytics.
Outputs, weights and settings stay under ignored out/. Original images are read only.
"""
import argparse
from collections import Counter, defaultdict
import hashlib
import json
import os
from pathlib import Path
import sys

from PIL import Image, ImageDraw
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from simkit.cvat import parse_xml, write_xml
from simkit.io import write_json, write_csv
from simkit.labels import ROAD


def audit_images(per_group=5):
    paths = sorted(p for p in (ROOT / 'ai_images').iterdir()
                   if p.suffix.lower() in ('.png', '.jpg', '.jpeg', '.webp'))
    expected = {f'g{g}_{i:02d}.png' for g in range(1, 6) for i in range(1, per_group + 1)}
    if {p.name for p in paths} != expected:
        raise ValueError(f'Missing: {expected - {p.name for p in paths}}; '
                         f'unexpected: { {p.name for p in paths} - expected}')
    rows, hashes, pixels, thumbs = [], {}, {}, {}
    for path in paths:
        with Image.open(path) as im:
            im.verify()
        with Image.open(path) as im:
            im.load()
            rgb = im.convert('RGB')
            digest = hashlib.sha256(path.read_bytes()).hexdigest()
            pixel_hash = hashlib.sha256(str(im.size).encode() + rgb.tobytes()).hexdigest()
            if digest in hashes or pixel_hash in pixels:
                raise ValueError(f'Duplicate image: {path.name}, {hashes.get(digest, pixels.get(pixel_hash))}')
            hashes[digest] = pixels[pixel_hash] = path.name
            thumbs[path.name] = np.asarray(rgb.resize((64, 36)), dtype=float)
            rows.append(dict(filename=path.name, width=im.width, height=im.height,
                             sha256=digest, pixel_sha256=pixel_hash, format=im.format))
    similar = []
    for i, a in enumerate(rows):
        for b in rows[i + 1:]:
            mae = float(np.abs(thumbs[a['filename']] - thumbs[b['filename']]).mean())
            if mae < 8:
                similar.append(dict(a=a['filename'], b=b['filename'], thumbnail_mae=mae))
    return paths, rows, similar


def iou(a, b):
    x, y = max(a[0], b[0]), max(a[1], b[1])
    r, t = min(a[2], b[2]), min(a[3], b[3])
    intersection = max(0, r-x) * max(0, t-y)
    union = (a[2]-a[0])*(a[3]-a[1]) + (b[2]-b[0])*(b[3]-b[1]) - intersection
    return intersection / union if union else 0


def final_review_flags(found, details, corrections):
    flags = []
    for filename, boxes in found.items():
        removed = {e['box'] - 1 for e in corrections.get(filename, []) if e.get('remove')}
        scores = [r['confidence'] for i, r in enumerate(details[filename]) if i not in removed]
        for index, (box, score) in enumerate(zip(boxes, scores), 1):
            reasons = []
            if score < .35:
                reasons.append('low_confidence_check_false_positive_or_wrong_class')
            if min(box['bounds'][2]-box['bounds'][0], box['bounds'][3]-box['bounds'][1]) < 30:
                reasons.append('near_20px_size_threshold')
            for other_index, other in enumerate(boxes[index:], index+1):
                if iou(box['bounds'], other['bounds']) > .5:
                    reasons.append(f'overlap_box_{other_index}_check_duplicate_or_class_not_proof_of_occlusion')
            if reasons:
                flags.append(dict(filename=filename, box=index, reasons=reasons))
    return flags


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--weights', type=Path, default=ROOT / 'out/weights/yolo26m.pt')
    parser.add_argument('--device', default='cpu')
    parser.add_argument('--imgsz', type=int, default=1280)
    parser.add_argument('--conf', type=float, default=0.20)
    parser.add_argument('--audit-only', action='store_true')
    parser.add_argument('--per-group', type=int, default=5)
    parser.add_argument('--corrections', type=Path,
                        help='Optional reviewed edits JSON: filename -> edits with 1-based box index, reason, remove/bounds/occluded/label')
    args = parser.parse_args()
    out = ROOT / 'out'
    out.mkdir(exist_ok=True)
    paths, audit, similar = audit_images(args.per_group)
    write_json(out / 'dataset_audit.json', dict(images=audit, groups=dict(Counter(
        p.name[:2] for p in paths)), near_duplicate_candidates=similar))
    print(json.dumps(dict(images=len(paths), groups=dict(Counter(p.name[:2] for p in paths)),
                          sizes=dict(Counter(f"{r['width']}x{r['height']}" for r in audit)),
                          near_duplicate_candidates=similar)), flush=True)
    if args.audit_only:
        return
    os.environ.setdefault('YOLO_CONFIG_DIR', str(out / 'ultralytics'))
    import torch
    import ultralytics
    from ultralytics import YOLO
    torch.set_num_threads(min(8, os.cpu_count() or 1))
    args.weights.parent.mkdir(parents=True, exist_ok=True)
    model = YOLO(str(args.weights))
    mapping = {'person': 'person', 'car': 'car', 'truck': 'car', 'bus': 'bus'}
    classes = [k for k, v in model.names.items() if v in mapping]
    if set(model.names[k] for k in classes) != set(mapping):
        raise ValueError('Weights do not have required COCO detection classes')
    sizes = {r['filename']: (r['width'], r['height']) for r in audit}
    found, details, rejected, flags = {}, {}, [], []
    for path in paths:
        w, h = sizes[path.name]
        result = model.predict(str(path), imgsz=args.imgsz, conf=args.conf, iou=0.5,
                               classes=classes, device=args.device, batch=1, max_det=1000,
                               save=False, verbose=False)[0]
        candidates = []
        for detection in result.boxes:
            raw_class = model.names[int(detection.cls.item())]
            bounds = detection.xyxy[0].cpu().tolist()
            bounds = [round(max(0, min(v, limit)), 2) for v, limit in zip(bounds, (w, h, w, h))]
            row = dict(label=mapping[raw_class], bounds=bounds,
                       confidence=float(detection.conf.item()), coco_class=raw_class)
            if bounds[2]-bounds[0] < 20 or bounds[3]-bounds[1] < 20:
                rejected.append(dict(filename=path.name, reason='dimension_below_20_original_px', **row))
            else:
                candidates.append(row)
        kept = []
        for row in sorted(candidates, key=lambda x: -x['confidence']):
            if any(row['label'] == other['label'] and iou(row['bounds'], other['bounds']) > .65 for other in kept):
                rejected.append(dict(filename=path.name, reason='mapped_class_nms_iou_above_0.65', **row))
            else:
                kept.append(row)
        found[path.name] = [dict(label=r['label'], bounds=r['bounds'], occluded='0',
                                 attributes={'source': 'auto', 'truncated': 'false'}) for r in kept]
        details[path.name] = kept
        for index, row in enumerate(kept):
            reasons = []
            if row['confidence'] < .35:
                reasons.append('low_confidence_possible_false_positive_or_wrong_class')
            if min(row['bounds'][2]-row['bounds'][0], row['bounds'][3]-row['bounds'][1]) < 30:
                reasons.append('near_size_threshold')
            for j, other in enumerate(kept[index+1:], index+1):
                overlap = iou(row['bounds'], other['bounds'])
                if overlap > .5:
                    reasons.append(f'overlap_with_box_{j+1}_check_duplicate_class_and_occlusion')
            if reasons:
                flags.append(dict(filename=path.name, box=index+1, reasons=reasons))
        print(f'{path.name}: {dict(Counter(r["label"] for r in kept))}', flush=True)
    corrections = json.loads(args.corrections.read_text(encoding='utf-8')) if args.corrections else {}
    for filename, edits in corrections.items():
        rows = found[filename]
        removals = set()
        for edit in edits:
            index = edit['box'] - 1
            assert 0 <= index < len(rows) and edit.get('reason'), edit
            if 'expected_bounds' in edit:
                assert all(abs(a-b) < .05 for a, b in zip(rows[index]['bounds'], edit['expected_bounds'])), 'Detection order changed; review corrections again'
            if edit.get('remove'):
                removals.add(index)
            else:
                for key in ('bounds', 'occluded', 'label'):
                    if key in edit:
                        rows[index][key] = edit[key]
        found[filename] = [row for i, row in enumerate(rows) if i not in removals]
    xml = out / 'boxes_prelabel.xml'
    write_xml(xml, 'Day17-ai-images', sizes, found)
    parsed = parse_xml(xml, 'Day17-ai-images', sizes, ROAD)
    assert parsed == found
    preview = out / 'prelabel_preview'
    preview.mkdir(exist_ok=True)
    counts, groups, totals = [], defaultdict(Counter), Counter()
    colors = {'person': '#ff4848', 'car': '#00e6ef', 'bus': '#ffdc00'}
    for path in paths:
        with Image.open(path) as im:
            im = im.convert('RGB')
        draw = ImageDraw.Draw(im)
        for index, box in enumerate(found[path.name], 1):
            draw.rectangle(box['bounds'], outline=colors[box['label']], width=3)
            draw.text((box['bounds'][0], max(0, box['bounds'][1]-13)),
                      f"{index}:{box['label']}", fill=colors[box['label']], stroke_width=1, stroke_fill='black')
        im.save(preview / path.name)
        counter = Counter(b['label'] for b in found[path.name])
        totals.update(counter)
        groups[path.name[:2]].update(counter)
        counts.append(dict(filename=path.name, group=path.name[:2],
                           **{k: counter[k] for k in ROAD}, total=sum(counter.values())))
    write_csv(out / 'prelabel_counts.csv', ['filename', 'group', *ROAD, 'total'], counts)
    write_csv(out / 'prelabel_group_counts.csv', ['group', *ROAD, 'total'], [
        dict(group=g, **{k: c[k] for k in ROAD}, total=sum(c.values())) for g, c in groups.items()])
    summary = dict(weights=str(args.weights.resolve()), weights_sha256=hashlib.sha256(args.weights.read_bytes()).hexdigest(),
                   torch=torch.__version__, ultralytics=ultralytics.__version__, cuda_available=torch.cuda.is_available(),
                   parameters=dict(device=args.device, imgsz=args.imgsz, conf=args.conf, iou=.5, mapped_nms_iou=.65,
                                   min_width=20, min_height=20, batch=1),
                   totals=dict(totals), groups={g: dict(c) for g, c in groups.items()}, images=counts,
                   detections_before_visual_edits=details, rejected=rejected, review_flags_before_visual_edits=flags,
                   visual_corrections=corrections,
                   review_flags=final_review_flags(found, details, corrections),
                   manual_review_required=[p.name for p in paths],
                   caveats=['All occluded flags default to 0: manually inspect, overlap is not occlusion.',
                            'YOLO can predict full extents behind occluders: adjust to visible extent.',
                            'Check riders, fog, backlighting, crowds, reflections and advertisements.',
                            'No visual review claimed by this automated script.'])
    write_json(out / 'prelabel_qc.json', summary)
    print(f'Validated {len(parsed)} images, {dict(totals)}; XML: {xml}', flush=True)


if __name__ == '__main__':
    main()
