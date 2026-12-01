# Report review lô ảnh CARLA

Kịch bản của lô: xem [SCENARIO.md](../SCENARIO.md). Mỗi ảnh điền 3 dòng; ảnh thứ hai vẽ [nhãn mô phỏng](../labels_carla/README.md). Cuối file viết tổng kết cho cả lô.

## 01. 0043cbf5.png

![0043cbf5.png](../data/class_pack/road/qc/rgb/0043cbf5.png)

![nhãn 0043cbf5.png](../labels_carla/overlay/0043cbf5.png)

- Hiện trạng: Có một người đi bộ phía trước xe buýt, xe buýt nằm ngang chắn cả hai làn đường, đúng với kịch bản. Trời tối nhưng không thấy mưa rõ, không có xe con trong ảnh.
- Nhận xét nhãn: Box và mask của cả người và xe buýt đều sát vật thể, nên giữ lại cả hai.
- Cần cải thiện kịch bản: Tăng mưa từ 42 lên 65 và bổ sung xe con trong khung hình. Thêm các vị trí người đi bộ từ vỉa hè đến giữa đường.

## 02. 097fbf54.png

![097fbf54.png](../data/class_pack/road/qc/rgb/097fbf54.png)

![nhãn 097fbf54.png](../labels_carla/overlay/097fbf54.png)

- Hiện trạng: Xe buýt nằm ngang, phần đuôi xe nằm sát vỉa hè và bị tán cây che một phần. Người đi bộ ở gần đầu xe, mặt đường có phản chiếu ánh đèn nhưng không thấy mưa rõ.
- Nhận xét nhãn: Mask xe buýt đã loại phần bị cây che, box bao đúng phần nhìn thấy. Người đi bộ được gán đầy đủ, visibility 100%.
- Cần cải thiện kịch bản: Điều chỉnh vị trí spawn của xe buýt để tránh chồng lên vỉa hè hoặc cây, đồng thời tăng độ ướt mặt đường.

## 03. 1351ff43.png

![1351ff43.png](../data/class_pack/road/qc/rgb/1351ff43.png)

![nhãn 1351ff43.png](../labels_carla/overlay/1351ff43.png)

- Hiện trạng: Xe buýt chắn ngang đường tại khu vực giao lộ, người đi bộ ở gần vạch vàng giữa đường. Khu vực xung quanh khá rộng nhưng không thấy phương tiện khác.
- Nhận xét nhãn: Box và mask của hai vật thể đều sát. Người đi bộ gần như không bị che khuất.
- Cần cải thiện kịch bản: Bổ sung 2-3 xe con tại giao lộ và thêm người đi bộ ở các hướng khác nhau để cảnh đa dạng hơn.

## 04. 1ec8b76a.png

![1ec8b76a.png](../data/class_pack/road/qc/rgb/1ec8b76a.png)

![nhãn 1ec8b76a.png](../labels_carla/overlay/1ec8b76a.png)

- Hiện trạng: Xe buýt bị thân cây và tán lá che một phần bên trái. Người đi bộ đang ở sát vỉa hè, phía bên phải có một xe con màu đỏ. Cảnh có đủ ba lớp yêu cầu.
- Nhận xét nhãn: Box và mask của cả ba vật thể khá sát. Xe buýt có visibility 92,6%, vẫn đủ rõ để nhận diện.
- Cần cải thiện kịch bản: Giữ ca che khuất bởi cây, bổ sung các frame người đi bộ từ vỉa hè tiến vào lòng đường. Thay đổi vị trí xe con để xuất hiện ở nhiều khoảng cách hơn.

## 05. 2b359456.png

![2b359456.png](../data/class_pack/road/qc/rgb/2b359456.png)

![nhãn 2b359456.png](../labels_carla/overlay/2b359456.png)

- Hiện trạng: Xe buýt chiếm phần lớn khung hình, người đi bộ ở giữa đường. Phía dưới gầm xe buýt chỉ nhìn thấy một phần rất nhỏ của xe con.
- Nhận xét nhãn: Box và mask của người và xe buýt đúng. Car #4 chỉ có visibility 1,2%, box 77x5 px, quá ít thông tin để nhận diện nên đề xuất lọc khỏi tập train.
- Cần cải thiện kịch bản: Tăng khoảng cách camera đến xe buýt và dịch vị trí xe con để nhìn thấy khoảng 30-50% thân xe.

## 06. 316d1bd3.png

![316d1bd3.png](../data/class_pack/road/qc/rgb/316d1bd3.png)

![nhãn 316d1bd3.png](../labels_carla/overlay/316d1bd3.png)

- Hiện trạng: Xe buýt nằm ngang tại đoạn đường cong, người đi bộ ở phía trước thân xe. Ánh sáng khá tối, không có xe con và mưa không rõ.
- Nhận xét nhãn: Nhãn người và xe buýt sát phần nhìn thấy, không thấy thiếu nhãn của các vật thể rõ ràng.
- Cần cải thiện kịch bản: Bổ sung xe con từ đoạn đường cong đi vào khung hình, tăng sương từ 12 lên 25 để tạo thêm ca hạn chế tầm nhìn.

## 07. 3c3a5540.png

![3c3a5540.png](../data/class_pack/road/qc/rgb/3c3a5540.png)

![nhãn 3c3a5540.png](../labels_carla/overlay/3c3a5540.png)

- Hiện trạng: Có xe buýt chắn ngang đường, một người đi bộ và xe con ở mép trái ảnh. Một xe con khác bị xe buýt che gần hết. Mặt đường có phản chiếu ánh sáng.
- Nhận xét nhãn: Box và mask của xe buýt, người và car #12 khá sát. Car #7 chỉ có visibility 18,3%, box 82x18 px, nên cân nhắc lọc do phần nhìn thấy quá ít.
- Cần cải thiện kịch bản: Điều chỉnh vị trí car #7 để lộ thêm thân xe. Giữ các trường hợp xe con bị cắt bởi mép ảnh để tăng độ đa dạng.

## 08. 40394169.png

![40394169.png](../data/class_pack/road/qc/rgb/40394169.png)

![nhãn 40394169.png](../labels_carla/overlay/40394169.png)

- Hiện trạng: Bối cảnh trong hầm, có ánh sáng nhân tạo và mặt đường phản chiếu khá rõ. Xe buýt chắn đường, người đi bộ ở gần bánh sau xe. Xe con gần như bị che hoàn toàn.
- Nhận xét nhãn: Box và mask của người và xe buýt đúng. Car #2 có visibility 3,1%, box 38x9 px, nên lọc vì khó nhận diện.
- Cần cải thiện kịch bản: Bổ sung xe con ở phần đường còn nhìn thấy trong hầm. Thay đổi độ sáng đèn để tạo thêm các trường hợp tương phản khác nhau.

## 09. 4cdef839.png

![4cdef839.png](../data/class_pack/road/qc/rgb/4cdef839.png)

![nhãn 4cdef839.png](../labels_carla/overlay/4cdef839.png)

- Hiện trạng: Xe buýt nằm ngang tại đoạn đường gần các tòa nhà, đầu xe sát vỉa hè. Người đi bộ ở nửa phải lòng đường. Cảnh khá vắng và không thấy mưa rõ.
- Nhận xét nhãn: Box và mask của hai vật thể đúng. Người đi bộ nhìn thấy toàn thân.
- Cần cải thiện kịch bản: Thay đổi góc xoay xe buýt khoảng 10-15 độ so với hiện tại nhưng vẫn giữ tình huống chắn đường. Bổ sung xe con và người trên vỉa hè.

## 10. 506e3c94.png

![506e3c94.png](../data/class_pack/road/qc/rgb/506e3c94.png)

![nhãn 506e3c94.png](../labels_carla/overlay/506e3c94.png)

- Hiện trạng: Xe buýt nằm ngang tại đoạn đường cong trong khu dân cư, phần đầu xe gần bãi cỏ. Người đi bộ ở gần bánh sau xe, không thấy xe con.
- Nhận xét nhãn: Box và mask của xe buýt và người đi bộ sát vật thể. Người đi bộ không bị che khuất.
- Cần cải thiện kịch bản: Điều chỉnh vị trí xe buýt để hạn chế lấn vào lề cỏ. Thêm xe con đi từ phía sau đoạn đường cong.

## 11. 5b7d2bfe.png

![5b7d2bfe.png](../data/class_pack/road/qc/rgb/5b7d2bfe.png)

![nhãn 5b7d2bfe.png](../labels_carla/overlay/5b7d2bfe.png)

- Hiện trạng: Xe buýt chắn ngang đường, người đi bộ ở gần giữa hai bánh xe. Mặt đường có nhiều vùng phản chiếu nhưng không thấy hạt mưa rõ ràng.
- Nhận xét nhãn: Nhãn của cả hai vật thể đều đúng, không thấy lỗi mask rõ ràng.
- Cần cải thiện kịch bản: Tăng độ ướt mặt đường lên 80 và thử tăng mưa từ 42 lên 65. Thêm người có áo mưa hoặc ô để thể hiện thời tiết rõ hơn.

## 12. 6274601d.png

![6274601d.png](../data/class_pack/road/qc/rgb/6274601d.png)

![nhãn 6274601d.png](../labels_carla/overlay/6274601d.png)

- Hiện trạng: Xe buýt ở khá gần camera, người đi bộ nằm về phía bánh sau xe và gần vạch vàng. Không thấy xe con, nền cảnh là khu vực có nhiều tòa nhà.
- Nhận xét nhãn: Box và mask của người đi bộ tách biệt với xe buýt dù hai vật thể chồng lên nhau trong ảnh. Cả hai đều đủ rõ để giữ lại.
- Cần cải thiện kịch bản: Thử tăng khoảng cách xe buýt lên 15-20 m và bổ sung các frame người đi bộ ở xa camera hơn.

## 13. 659549ba.png

![659549ba.png](../data/class_pack/road/qc/rgb/659549ba.png)

![nhãn 659549ba.png](../labels_carla/overlay/659549ba.png)

- Hiện trạng: Xe buýt chắn ngang đường hẹp, đầu xe nằm gần bức tường bên phải. Ánh sáng phản chiếu mạnh trên tường, có hai xe con bị che khuất.
- Nhận xét nhãn: Nhãn xe buýt và người đúng. Car #2 có visibility 2,8%, box 80x6 px, nên lọc. Car #17 có visibility 26,5%, box 23x29 px, có thể giữ làm ca khó nếu phần nhìn thấy đủ nhận diện.
- Cần cải thiện kịch bản: Dịch xe buýt ra xa tường và thay đổi vị trí hai xe con để tạo nhiều mức độ che khuất khác nhau.

## 14. 6b3f55f3.png

![6b3f55f3.png](../data/class_pack/road/qc/rgb/6b3f55f3.png)

![nhãn 6b3f55f3.png](../labels_carla/overlay/6b3f55f3.png)

- Hiện trạng: Xe buýt chắn ngang đường, người đi bộ ở trước thân xe. Có một xe con màu đỏ phía bên phải và bị cắt một phần bởi mép ảnh.
- Nhận xét nhãn: Cả ba vật thể được gán đúng. Box của xe con sát phần nằm trong khung hình, visibility 96,8%, nên giữ lại.
- Cần cải thiện kịch bản: Thay đổi vị trí xe con để có thêm các frame nhìn thấy toàn bộ xe, đồng thời giữ ca bị cắt ở mép ảnh.

## 15. 72f550e0.png

![72f550e0.png](../data/class_pack/road/qc/rgb/72f550e0.png)

![nhãn 72f550e0.png](../labels_carla/overlay/72f550e0.png)

- Hiện trạng: Xe buýt nằm ngang, phần đuôi gần vỉa hè và đầu xe hướng về phía tường. Người đi bộ ở gần bánh trước. Không thấy xe con.
- Nhận xét nhãn: Box và mask của người và xe buýt đều sát, người đi bộ gần như nhìn thấy toàn thân.
- Cần cải thiện kịch bản: Chọn vị trí đường rộng hơn hoặc điều chỉnh vị trí spawn để xe buýt không nằm quá sát tường. Bổ sung xe con ở khoảng trống phía trước.

## 16. 8a6f0943.png

![8a6f0943.png](../data/class_pack/road/qc/rgb/8a6f0943.png)

![nhãn 8a6f0943.png](../labels_carla/overlay/8a6f0943.png)

- Hiện trạng: Ngoài người đi bộ chính còn có một người khác trên vỉa hè bên phải. Hai người có ngoại hình khác nhau, xe buýt vẫn chắn ngang đường.
- Nhận xét nhãn: Box và mask của xe buýt và hai người đều đúng. Cả hai người nhìn thấy gần như toàn bộ, nên giữ lại.
- Cần cải thiện kịch bản: Thêm các frame người thứ hai tiến ra lòng đường hoặc bị xe buýt che một phần để tăng tình huống nguy hiểm có nhiều người.

## 17. 8ebd5b5d.png

![8ebd5b5d.png](../data/class_pack/road/qc/rgb/8ebd5b5d.png)

![nhãn 8ebd5b5d.png](../labels_carla/overlay/8ebd5b5d.png)

- Hiện trạng: Xe buýt chắn ngang đường, người đi bộ nằm gần bánh sau và vạch vàng. Một số phần dưới xe trông như chưa tiếp xúc tự nhiên với mặt đường.
- Nhận xét nhãn: Box và mask của hai vật thể sát. Đây là vấn đề về độ chân thực của ảnh chứ không phải lỗi gán nhãn.
- Cần cải thiện kịch bản: Kiểm tra tọa độ Z khi spawn xe buýt và để xe ổn định trên mặt đường trước khi chụp ảnh.

## 18. 96ed17c4.png

![96ed17c4.png](../data/class_pack/road/qc/rgb/96ed17c4.png)

![nhãn 96ed17c4.png](../labels_carla/overlay/96ed17c4.png)

- Hiện trạng: Xe buýt chiếm phần lớn chiều ngang ảnh, đuôi xe nằm gần vỉa hè trái. Người đi bộ ở giữa đường, mặt đường có phản chiếu ánh sáng.
- Nhận xét nhãn: Người đi bộ có box 52x163 px, visibility 100%. Mask người và xe buýt được tách rõ, nên giữ lại.
- Cần cải thiện kịch bản: Tăng khoảng cách camera đến xe buýt để thấy thêm bối cảnh xung quanh và bổ sung người ở phía sau xe.

## 19. 9aa52ae6.png

![9aa52ae6.png](../data/class_pack/road/qc/rgb/9aa52ae6.png)

![nhãn 9aa52ae6.png](../labels_carla/overlay/9aa52ae6.png)

- Hiện trạng: Xe buýt chắn ngang tại giao lộ có đèn tín hiệu. Người đi bộ ở giữa đường, mặt đường có vùng nước phản chiếu. Không có xe khác trong ảnh dù bối cảnh là giao lộ.
- Nhận xét nhãn: Box người khá hẹp do góc nhìn nghiêng nhưng vẫn sát vật thể. Mask của người và xe buýt đúng.
- Cần cải thiện kịch bản: Bổ sung xe con dừng chờ tại đèn tín hiệu và thêm người đi bộ qua đường từ hai hướng.

## 20. a126bc19.png

![a126bc19.png](../data/class_pack/road/qc/rgb/a126bc19.png)

![nhãn a126bc19.png](../labels_carla/overlay/a126bc19.png)

- Hiện trạng: Xe buýt nằm ngang bên dưới công trình cầu, đầu xe gần cột bê tông. Người đi bộ ở gần bánh trước, không thấy xe con.
- Nhận xét nhãn: Box và mask của hai vật thể khá sát, không thấy nhãn lấn sang cột bê tông.
- Cần cải thiện kịch bản: Kiểm tra khoảng cách xe buýt với cột cầu để tránh va chạm hoặc xuyên vật thể. Bổ sung người bị cột che một phần.

## 21. a3cc7d29.png

![a3cc7d29.png](../data/class_pack/road/qc/rgb/a3cc7d29.png)

![nhãn a3cc7d29.png](../labels_carla/overlay/a3cc7d29.png)

- Hiện trạng: Xe buýt chắn ngang tại giao lộ, người đi bộ nằm phía trái thân xe. Có xe con màu tối với đèn pha phía bên trái và một phần rất nhỏ của xe khác dưới gầm xe buýt.
- Nhận xét nhãn: Nhãn xe buýt và người đúng. Car #4 có visibility 58%, vẫn nhận diện được nên giữ. Car #2 chỉ có visibility 0,1%, box 6x2 px, nên lọc.
- Cần cải thiện kịch bản: Giữ ca xe con bị che một phần, điều chỉnh car #2 để xuất hiện rõ hơn. Thêm các mức độ sáng đèn pha khác nhau.

## 22. aa16401a.png

![aa16401a.png](../data/class_pack/road/qc/rgb/aa16401a.png)

![nhãn aa16401a.png](../labels_carla/overlay/aa16401a.png)

- Hiện trạng: Xe buýt bị cột bê tông che một phần bên trái trong hầm. Người đi bộ nằm ở vùng có ánh sáng tốt hơn, mặt đường có phản chiếu.
- Nhận xét nhãn: Mask xe buýt không lấn sang cột, visibility 86,2%. Người đi bộ được gán đầy đủ. Nên giữ ảnh làm ca che khuất.
- Cần cải thiện kịch bản: Thêm các vị trí xe buýt và người đi bộ gần cột với mức độ che khuất khác nhau, khoảng 25%, 50% và 75%.

## 23. b5167bd2.png

![b5167bd2.png](../data/class_pack/road/qc/rgb/b5167bd2.png)

![nhãn b5167bd2.png](../labels_carla/overlay/b5167bd2.png)

- Hiện trạng: Xe buýt chắn ngang đoạn đường dưới cầu, phần đầu xe nằm trên khu vực sát vỉa hè. Người đi bộ ở giữa đường, ánh sáng trong ảnh khá mạnh.
- Nhận xét nhãn: Box và mask của xe buýt và người đi bộ đúng, cả hai vật thể đều nhìn thấy rõ.
- Cần cải thiện kịch bản: Điều chỉnh vị trí xe buýt để bánh xe tiếp xúc hợp lý với mặt đường. Giảm bớt ánh sáng nhân tạo ở một số lần sinh ảnh để tạo ca thiếu sáng.

## 24. ba18d40f.png

![ba18d40f.png](../data/class_pack/road/qc/rgb/ba18d40f.png)

![nhãn ba18d40f.png](../labels_carla/overlay/ba18d40f.png)

- Hiện trạng: Xe buýt bị cột lớn che phần giữa thân xe. Người đi bộ nằm trong vùng tối phía trước cột nên rất khó nhìn bằng mắt thường.
- Nhận xét nhãn: Mask xe buýt đã loại phần bị cột che, visibility 66%. Box xe buýt chứa cả vùng cột do phải bao hai phần còn nhìn thấy, đây không phải lỗi. Người có visibility 100% nhưng khó nhận diện do thiếu sáng.
- Cần cải thiện kịch bản: Giữ ảnh làm ca khó, thêm các frame người đi bộ ra khỏi vùng tối. Điều chỉnh vị trí và cường độ đèn trong hầm để có nhiều mức ánh sáng.

## 25. cac46a37.png

![cac46a37.png](../data/class_pack/road/qc/rgb/cac46a37.png)

![nhãn cac46a37.png](../labels_carla/overlay/cac46a37.png)

- Hiện trạng: Xe buýt chắn ngang gần vạch dành cho người đi bộ. Trời khá tối, có một xe con màu đỏ bị che một phần phía sau xe buýt.
- Nhận xét nhãn: Nhãn người và xe buýt đúng. Car #6 có visibility 45,7%, box 57x36 px, có thể giữ. Car #2 có box 3x3 px, visibility 0,2%, nên lọc.
- Cần cải thiện kịch bản: Thêm các frame người đi bộ thực sự đi qua vạch sang đường. Tăng độ ướt mặt đường và thay đổi vị trí xe con để thấy rõ hơn.

## 26. d5f2d73a.png

![d5f2d73a.png](../data/class_pack/road/qc/rgb/d5f2d73a.png)

![nhãn d5f2d73a.png](../labels_carla/overlay/d5f2d73a.png)

- Hiện trạng: Xe buýt nằm ngang tại đoạn đường dưới cầu, người đi bộ nằm trước thân xe. Mặt đường phản chiếu khá rõ, phía xa bên trái có một xe con rất nhỏ.
- Nhận xét nhãn: Box và mask người và xe buýt đúng. Car #4 có visibility 100% nhưng box chỉ 9x4 px, nên lọc vì kích thước quá nhỏ.
- Cần cải thiện kịch bản: Đưa xe con phía xa đến gần camera hơn. Kiểm tra lại độ cao spawn xe buýt vì bánh xe trông chưa tiếp xúc tự nhiên với mặt đường.

## 27. dc597ecd.png

![dc597ecd.png](../data/class_pack/road/qc/rgb/dc597ecd.png)

![nhãn dc597ecd.png](../labels_carla/overlay/dc597ecd.png)

- Hiện trạng: Một vật cản lớn bên trái che mất một phần xe buýt và chiếm nhiều diện tích khung hình. Người đi bộ nằm trong vùng rất tối, mặt đường có phản chiếu ánh sáng.
- Nhận xét nhãn: Mask xe buýt đúng phần nhìn thấy, visibility 79,7%. Người đi bộ có visibility 100% nhưng rất khó nhìn do thiếu sáng. Nên giữ làm ca khó sau khi kiểm tra chất lượng ảnh.
- Cần cải thiện kịch bản: Điều chỉnh vị trí camera để tránh vật cản chiếm quá nhiều khung hình. Bổ sung các frame người đi bộ di chuyển từ vùng tối ra vùng sáng.

## 28. e04b23dc.png

![e04b23dc.png](../data/class_pack/road/qc/rgb/e04b23dc.png)

![nhãn e04b23dc.png](../labels_carla/overlay/e04b23dc.png)

- Hiện trạng: Xe buýt chắn ngang đường, người đi bộ chính ở gần đầu xe. Có thêm một người phía xa trên vỉa hè bên phải. Không thấy xe con.
- Nhận xét nhãn: Box và mask của xe buýt và hai người đều sát. Người thứ hai có box 40x92 px, đủ lớn để nhận diện nên giữ lại.
- Cần cải thiện kịch bản: Thay đổi hướng di chuyển của người thứ hai để tạo tình huống nhiều người băng qua đường, bổ sung xe con tại khu vực giao lộ.

## 29. e2d4c819.png

![e2d4c819.png](../data/class_pack/road/qc/rgb/e2d4c819.png)

![nhãn e2d4c819.png](../labels_carla/overlay/e2d4c819.png)

- Hiện trạng: Xe buýt nằm ngang tại giao lộ có đèn tín hiệu, đầu xe gần cột đèn bên phải. Người đi bộ ở gần bánh sau, không có phương tiện khác.
- Nhận xét nhãn: Box và mask của người và xe buýt đúng. Không thấy lỗi nhãn rõ ràng.
- Cần cải thiện kịch bản: Điều chỉnh vị trí xe buýt để tránh nằm quá sát cột đèn. Bổ sung xe con dừng tại giao lộ và tăng số người đi bộ.

## 30. f49a4e3a.png

![f49a4e3a.png](../data/class_pack/road/qc/rgb/f49a4e3a.png)

![nhãn f49a4e3a.png](../labels_carla/overlay/f49a4e3a.png)

- Hiện trạng: Xe buýt chắn ngang đường, đầu xe gần bức tường có ánh sáng phản chiếu mạnh. Người đi bộ nằm trước nửa bên phải xe, xe con gần như bị che hết.
- Nhận xét nhãn: Box và mask của người và xe buýt đúng. Car #2 có visibility 9,4%, box 81x11 px, nên lọc vì phần nhìn thấy quá ít.
- Cần cải thiện kịch bản: Thay đổi vị trí xe con để lộ thêm thân xe, điều chỉnh hướng đèn pha và khoảng cách xe buýt với tường.

## Tổng kết cả lô

### 1. Ba vấn đề lặp lại nhiều nhất

- Thời tiết chưa thể hiện rõ kịch bản đêm mưa. Phần lớn ảnh có trời tối và mặt đường phản chiếu ánh sáng nhưng khó thấy mưa trực tiếp. Một số khu vực có ánh sáng nhân tạo khá mạnh.

- Mật độ và độ đa dạng vật thể nhìn thấy còn thấp. Trong 30 ảnh đều có xe buýt và người đi bộ chính, nhưng chỉ 10/30 ảnh có xe con nhìn thấy và chỉ 2/30 ảnh có thêm người đi bộ thứ hai. Ngoại hình người đi bộ chính và mẫu xe buýt lặp lại nhiều.

- Vị trí xe buýt trong một số ảnh chưa tự nhiên, nằm sát tường, cột, cây hoặc lấn lên vỉa hè. Một số ảnh có cảm giác bánh xe chưa tiếp xúc đúng với mặt đường. Xe buýt nằm ngang là đúng kịch bản, nhưng vẫn cần đảm bảo tính vật lý.

### 2. Nhận xét chung về nhãn

Thống kê từ objects.json, chỉ tính vật thể có bounding box:

| Lớp | Số lượng box | Số ảnh có nhãn |
|---|---:|---:|
| bus | 30 | 30/30 |
| person | 32 | 30/30 |
| car | 14 | 10/30 |
| Tổng | 76 | |

Đối chiếu box, instance mask và semantic mask không phát hiện sai lệch về tọa độ box, số pixel nhìn thấy và lớp của các instance đã kiểm tra.

Tuy nhiên, một số xe con có visibility rất thấp hoặc kích thước quá nhỏ. Ví dụ:

- 2b359456.png: car #4, visibility 1,2%.
- a3cc7d29.png: car #2, visibility 0,1%.
- cac46a37.png: car #2, box 3x3 px.
- d5f2d73a.png: car #4, visibility 100% nhưng box chỉ 9x4 px.

Nên lọc những nhãn quá nhỏ hoặc không đủ thông tin nhận diện khỏi tập train. Các trường hợp bị che một phần nhưng vẫn nhận diện được nên giữ lại để model học các ca khó.

Visibility cao không đồng nghĩa với vật thể dễ nhìn. Ví dụ người đi bộ trong ảnh ba18d40f.png và dc597ecd.png có visibility 100% nhưng nằm trong vùng tối.

### 3. Tình huống còn thiếu

- Người đi bộ xuất hiện từ phía sau xe buýt với nhiều mức độ che khuất.
- Trẻ em, người cao tuổi, người mặc áo mưa và người có trang phục khác nhau.
- Nhiều người đi bộ băng qua đường cùng lúc.
- Xe con xuất hiện rõ ở phía trước, phía sau và hai bên xe buýt.
- Mưa lớn, sương dày, ánh sáng yếu và ánh đèn gây chói.
- Bối cảnh đường phố Việt Nam, ngõ hẹp và giao thông đông đúc.
- Xe buýt ở nhiều khoảng cách và góc xoay khác nhau nhưng vẫn giữ tình huống chắn tầm nhìn.

### 4. Đề xuất kịch bản cho lần chạy sau

| Tham số | Hiện tại | Đề xuất |
|---|---|---|
| Seed | 1729 | Thử thêm 1730, 1731, 1732 |
| Góc mặt trời | -8 độ | Thử -5, -12 và -15 độ |
| Mưa | 42 | Thử 65 và 80 |
| Mây | 66 | Thử 80 và 90 |
| Sương | 12 | Thử 25 và 40 |
| Độ ướt mặt đường | Chưa nêu | Thử 60 và 80 |
| Khoảng cách xe buýt | 10-12 m | Thêm 8, 15 và 20 m |
| Góc xoay xe buýt | Gần ngang đường | Thử thêm các góc lệch 10-20 độ |
| Xe con | Một xe phía trước và xe tự do | Bố trí thêm 2-4 xe trong vùng camera |
| Người đi bộ | Người chính và người phụ ở một số frame | Tăng đa dạng ngoại hình, vị trí và mức độ che khuất |

Giữ nguyên mục tiêu chính của S-01 là nhận diện người đi bộ trong tình huống xe buýt chắn ngang tầm nhìn. Kiểm tra vị trí spawn, độ cao Z và va chạm của xe buýt trước khi thu ảnh.

Sau khi sinh dữ liệu, có thể thử lọc box có chiều rộng hoặc chiều cao dưới 20 px, hoặc visibility dưới 10%. Đây là ngưỡng đề xuất cho tập train, không phải ngưỡng bắt buộc của đề bài. Những ca đặc biệt cần được kiểm tra lại trước khi quyết định loại bỏ.

Lô ảnh hiện tại phù hợp với tình huống chính của S-01 nhưng còn thiếu độ đa dạng về thời tiết, người đi bộ, phương tiện và che khuất. Cần bổ sung các nhóm ảnh AI để bù lại những tình huống còn thiếu, đặc biệt là bối cảnh giao thông Việt Nam.
