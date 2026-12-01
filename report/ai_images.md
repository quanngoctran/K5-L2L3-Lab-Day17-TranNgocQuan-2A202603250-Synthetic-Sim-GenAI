
# Ảnh sinh bằng AI

## 1. Model / công cụ

- Google Gemini (Nano Banana): sinh ảnh giao thông thực tế.
- ChatGPT Image: sinh ảnh và thử nghiệm các bố cục khác nhau.
- Stable Diffusion v1.5 trên Google Colab: thử nghiệm theo GUIDE.md, chất lượng ảnh chưa đạt yêu cầu nên không sử dụng các ảnh thử nghiệm này.

Mục tiêu là bổ sung các tình huống còn thiếu trong lô CARLA, phục vụ nhận diện ba lớp person, car và bus trong bối cảnh giao thông Việt Nam.

## 2. Prompt

### G1 - Trẻ em xuất hiện từ vùng khuất của xe buýt đang đỗ

Create a photorealistic automotive dashcam image for a pedestrian detection training dataset in Vietnam.

Scene composition:
- The camera is mounted inside a stationary passenger car on a Vietnamese residential street.
- A full-size city bus is parked parallel to the right curb, facing away from the camera.
- The entire bus must fit inside the image. Its rear is closer to the camera and its front is farther away.
- A pedestrian crossing is located beyond the front of the parked bus, not between the bus and the camera car.
- A schoolchild wearing a backpack is walking across that pedestrian crossing, with the bus partially blocking the camera's view of the child.
- The bus must visibly overlap part of the child's silhouette in the image. The child must not be standing alongside the middle of the bus.
- All nearby vehicles are stationary and yielding to the pedestrian.

Authentic Vietnamese architecture, ordinary residential street, realistic vehicle dimensions, correct human anatomy, natural daylight, realistic road perspective, unedited wide-angle dashcam photograph, 16:9 aspect ratio.

No collision, no injury, no cinematic effects, no bounding boxes, no annotations, no collage.

### G2 - Đêm mưa, người băng qua đường

Prompt mô tả tổng hợp:

Generate 4 independent photorealistic dashcam photographs of Vietnamese streets at night during heavy rain.

Include adult pedestrians crossing the road, passenger cars, city buses, wet road surfaces, rain droplets, puddles and realistic reflections from headlights and streetlights.

Vary pedestrian positions, rain intensity, vehicle positions and lighting conditions.

Authentic Vietnamese architecture, realistic human anatomy, accurate vehicle proportions, ordinary automotive dashcam perspective, 16:9 aspect ratio.

No annotations, bounding boxes, collage or cinematic effects.

### G3 - Ngõ hẹp ban ngày

Generate 4 independent photorealistic dashcam photographs of narrow Vietnamese residential alleys during daytime.

Each alley is only 3–5 meters wide, with closely spaced houses, several parked passenger cars, and multiple adult pedestrians walking naturally. Include different street layouts, vehicle colors, pedestrian positions, and lighting conditions.

Realistic Vietnamese architecture, authentic road perspective, natural human anatomy, accurate vehicle proportions, 16:9.

No buses, no zebra crossings, no wide avenues, no annotations, no collage.

### G4 - Sương mù hoặc ngược sáng

Generate 4 separate photorealistic dashcam photographs for an automotive object detection dataset in Vietnam.

Scenario: reduced visibility caused by dense fog or strong sunlight glare.

Image 1: A Vietnamese mountain road in dense morning fog, a passenger bus ahead, two cars and an adult pedestrian walking along the roadside.

Image 2: A rural Vietnamese road with thick fog, several vehicles at different distances, an adult pedestrian partially obscured by mist.

Image 3: A suburban Vietnamese road facing the low rising sun, strong backlighting, silhouettes of pedestrians, cars and a city bus.

Image 4: A Vietnamese urban street at sunrise, direct sunlight glare through the windshield, multiple cars, a bus and pedestrians near the sidewalk.

Realistic vehicle geometry, natural human anatomy, authentic Vietnamese surroundings, physically accurate lighting, ordinary automotive dashcam perspective, 16:9 aspect ratio.

Generate four independent images, not a collage. No annotations, bounding boxes, artificial HUD, cinematic filters or decorative text.

### G5 - Giờ tan tầm đông đúc

Generate 4 separate photorealistic automotive dashcam photographs of crowded Vietnamese city streets during evening rush hour, approximately 5–6 PM.

Image 1: A congested Hanoi intersection with city buses, passenger cars, many motorcyclists and pedestrians crossing.

Image 2: A busy Ho Chi Minh City avenue with slow-moving traffic, multiple cars, buses, motorcyclists and pedestrians walking along the roadside.

Image 3: A crowded Vietnamese commercial street during rush hour, cars and buses partially occluding one another, motorcyclists between vehicles, pedestrians near storefronts.

Image 4: A congested intersection at dusk, vehicles waiting at a traffic light, several buses, cars, motorcyclists and pedestrians at a zebra crossing.

Authentic Vietnamese mixed traffic, realistic traffic density, natural human anatomy, accurate vehicle proportions, realistic perspective and partial object occlusion, natural late-afternoon lighting, ordinary dashcam photography, 16:9 aspect ratio.

Generate four independent images, not a collage. No accidents, duplicated people, deformed vehicles, bounding boxes, annotations or artificial HUD.

### Prompt thử nghiệm ban đầu

Các prompt gợi ý trong SCENARIO.md cũng được sử dụng để thử nghiệm, đặc biệt với Stable Diffusion v1.5 trên Google Colab.

Sau khi kiểm tra ảnh, prompt được bổ sung các yêu cầu về vị trí vật thể, che khuất, góc nhìn camera và độ chân thực.

## 3. Thống kê ảnh

| Nhóm | Số ảnh sinh | Số ảnh giữ | Số ảnh loại |
|---|---:|---:|---:|
| G1 | 23 | 5 | 18 |
| G2 | 13 | 5 | 8 |
| G3 | 16 | 5 | 11 |
| G4 | 15 | 5 | 10 |
| G5 | 10 | 5 | 5 |
| Tổng | 77 | 25 | 52 |

Bộ ảnh cuối gồm 25 ảnh, mỗi nhóm G1–G5 có 5 ảnh. Sau khi chọn 20 ảnh ban đầu, mỗi nhóm được sinh bổ sung đúng 1 ảnh và giữ lại.

## 4. Lỗi thường gặp ở ảnh AI

- Stable Diffusion v1.5 sinh ảnh có chất lượng thấp, chưa đáp ứng yêu cầu về độ chân thực.
- Người đi bộ xuất hiện sai vị trí so với xe buýt.
- Xe buýt không thực sự che khuất người đi bộ theo góc nhìn camera.
- Model hiểu sai vị trí đầu và đuôi xe buýt.
- Khi chuyển kịch bản, một số ảnh vẫn lặp lại nội dung của nhóm trước.
- Một số ảnh có watermark hoặc thông tin camera không cần thiết.
- Cần kiểm tra hình dạng phương tiện, giải phẫu người và phối cảnh trước khi giữ ảnh.

## 5. So sánh với ảnh CARLA

### Ưu điểm của ảnh AI

- Bối cảnh đường phố Việt Nam chân thực hơn.
- Có thể bổ sung nhanh nhiều tình huống mà lô CARLA còn thiếu.
- Đa dạng về ngoại hình người, phương tiện, kiến trúc và điều kiện ánh sáng.
- Có thể thay đổi kịch bản thông qua prompt mà không cần dựng lại môi trường mô phỏng.

### Hạn chế của ảnh AI

- Khó kiểm soát chính xác vị trí, kích thước và quan hệ che khuất giữa các vật thể.
- Có thể sinh sai hình dạng người hoặc phương tiện.
- Không có sẵn bounding box, instance mask và visibility như CARLA.
- Phải kiểm tra chất lượng và gán nhãn sau khi sinh ảnh.
- Không đảm bảo tính vật lý và khả năng tái lập chính xác như môi trường mô phỏng.

Ảnh AI được sử dụng để bổ sung những tình huống còn thiếu của CARLA, không thay thế hoàn toàn dữ liệu mô phỏng hoặc dữ liệu thực tế.

## 6. Gán nhãn và kiểm tra

Dùng YOLO26m pretrained COCO để tạo nhãn sơ bộ trên CPU, với imgsz 1280 và confidence 0,20. Nhãn person được giữ nguyên; car và truck được gộp thành car; bus được giữ nguyên. Không xuất nhãn motorcycle hoặc bicycle. Người điều khiển xe hai bánh được gán riêng vào lớp person.

Box có chiều rộng hoặc chiều cao dưới 20 px trên ảnh gốc được lọc trước khi xuất. Nhãn sơ bộ được kiểm tra và chỉnh sửa bằng công cụ của bài lab, sau đó lưu tại `ai_images/boxes.xml`. Các box cần bám phần nhìn thấy của vật thể; thuộc tính occluded được kiểm tra theo ảnh, không suy ra chỉ từ box chồng nhau.

| Lớp | Số box trong XML |
|---|---:|
| person | 157 |
| car | 103 |
| bus | 23 |
| Tổng | 283 |

Sau lần chỉnh sửa nhãn mới nhất, XML có 35 box được đánh dấu occluded và 12 box được đánh dấu truncated. Hai thuộc tính có thể cùng xuất hiện trên một box nên không cộng hai số này để tính tổng vật thể.

XML chứa đủ 25 ảnh và đã được kiểm tra tên file, kích thước, lớp và tọa độ bằng parser của repo. Kiểm tra định dạng không thay thế việc rà chất lượng nhãn trên ảnh. Những ca khó gồm người và xe ở xa trong mưa hoặc sương, người bị che khuất, người lái xe máy và phản chiếu trên kính hoặc nắp capo.
