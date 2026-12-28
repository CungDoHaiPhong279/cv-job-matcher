# Plan tổng: công cụ chấm CV theo tin tuyển dụng

Thiết kế: [thiet-ke.md](thiet-ke.md). Plan con chi tiết: [chuẩn bị và chu kỳ 1](plans/chu-ky-1.md).
Tính theo 4–5 giờ/tuần. Giờ là ước lượng từ lúc người làm còn tự viết code; từ 23/12/2026 Claude viết code nên có thể thừa. Cuối mỗi chu kỳ so với giờ thật rồi chỉnh chu kỳ sau.

**Đích 28/02/2027:** repo công khai, demo với dữ liệu mẫu, bảng số liệu trên tập test, và tự giải thích được mọi phần.

## Các mốc

Mỗi mốc là một Milestone trên GitHub. Mỗi dòng task là một Issue.
Loại: **T** = Task (biết trước cách làm), **TN** = Thí nghiệm (xong khi có số liệu và kết luận, kể cả khi thất bại).

### M0. Chuẩn bị: 22/12 – 10/01 (khoảng 5 giờ)
Kết quả: đi trọn được một vòng Issue → nhánh → PR → merge, có dữ liệu đầu tiên.

| # | Task | Loại | Giờ | Cần xong trước |
|---|---|---|---|---|
| 0.1 | Tạo repo và bảng Projects | T | 0,75 | |
| 0.2 | PR đầu tiên: README | T | 0,75 | 0.1 |
| 0.3 | Khung Python và CI | T | 1 | 0.2 |
| 0.4 | 3 CV giả và 2 tin | T | 1,5 | 0.2 |
| 0.5 | Hỏi 3 người bạn về nỗi lo khi nộp đơn | TN | 0,5 | |

### M1. Bản một prompt chạy và đo được: 11/01 – 24/01 (khoảng 10 giờ)
Kết quả: chấm được một cặp CV và tin bằng dòng lệnh, có số liệu đầu tiên trên 8 cặp dev.

| # | Task | Loại | Giờ | Cần xong trước |
|---|---|---|---|---|
| 1.1 | Kiểu dữ liệu và công thức tính điểm | T | 1,5 | 0.3 |
| 1.2 | Kiểm tra câu trích có thật | T | 1 | 1.1 |
| 1.3 | Đọc dữ liệu và nhãn từ file | T | 0,75 | 1.1 |
| 1.4 | Lớp gọi Gemini | T | 1,25 | 0.3 |
| 1.5 | Gắn nhãn đủ 8 cặp dev | T | 2 | 0.4, 1.3 |
| 1.6 | Cách A: một prompt, chạy bằng dòng lệnh | T | 1,5 | 1.2, 1.3, 1.4 |
| 1.7 | Tính chỉ số đánh giá | T | 1 | 1.1 |
| 1.8 | Đo cách A trên dev | TN | 0,75 | 1.5, 1.6, 1.7 |

Tập kỹ năng nhóm: tự tạo và gỡ một xung đột code (trong 1.2).

### M2. Bản nhiều bước và so sánh: 25/01 – 05/02 (khoảng 7 giờ, giáp Tết)
Kết quả: biết chia nhiều bước có tốt hơn một prompt không, có bảng phân loại lỗi.

| # | Task | Loại | Giờ | Cần xong trước |
|---|---|---|---|---|
| 2.1 | Gọi lại một lần khi câu trích sai (dùng chung cho A và B) | T | 0,75 | M1 |
| 2.2 | Cách B, bước ②: tìm câu trích | T | 1,5 | 2.1 |
| 2.3 | Cách B, bước ④: xếp mức từ câu trích đã kiểm | T | 1,5 | 2.2 |
| 2.4 | So A với B trên dev, chọn theo tiêu chí ở mục 7 của thiết kế | TN | 1 | 2.3 |
| 2.5 | Đọc từng lỗi, phân loại, thử tối đa 2 cách sửa prompt | TN | 1,5 | 2.4 |
| 2.6 | Soát một PR có lỗi cài sẵn do Claude viết | T | 0,5 | |

**Nghỉ Tết: 06/02 – 14/02.** Không giao việc.

### M3. Sản phẩm dùng thử được: 15/02 – 28/02 (khoảng 9 giờ)
Kết quả: demo công khai với dữ liệu mẫu, số liệu cuối trên test, README hoàn chỉnh.

| # | Task | Loại | Giờ | Cần xong trước |
|---|---|---|---|---|
| 3.1 | 3 CV, 2 tin và nhãn của 6 cặp test | T | 2 | |
| 3.2 | Bước ①: tách yêu cầu, so với danh sách gắn tay | T | 2 | |
| 3.3 | Giao diện Streamlit với kết quả mẫu đã lưu, có dòng "không phải khả năng đỗ" | T | 1,5 | 3.2 |
| 3.4 | Đo một lần trên test: A, B và toàn tuyến | TN | 1 | 3.1, 3.2 |
| 3.5 | Đưa demo lên mạng | T | 0,5 | 3.3 |
| 3.6 | README: kiến trúc, số liệu, hạn chế; tập nói 3 phút | T | 1 | 3.4 |
| 3.7 | Tập Git Flow: `release-1.0`, thẻ `v1.0`, một `hotfix` | T | 0,5 | 3.6 |

Đầu M3 cần quyết: có dùng khóa Gemini trả phí để mở ô dán CV thật không. Nếu không thì demo chỉ dùng CV mẫu.

## Rủi ro lớn nhất

| Rủi ro | Dấu hiệu | Xử lý |
|---|---|---|
| Không đủ giờ | Cuối tuần 17/01 chưa xong 1.3 | Giảm dev còn 6 cặp |
| Gắn nhãn lúc thế này lúc thế khác | Gắn lại 1 cặp sau vài ngày, lệch hơn 1 nhãn | Bổ sung bảng trường hợp khó ở thiết kế mục 3 |
| Hết lượt gọi Gemini miễn phí | Lỗi 429 | Dùng kết quả đã lưu, chạy tiếp hôm sau |
| Code chạy nhưng người làm không hiểu | Không trả lời được câu "Tự hỏi" của task | Chưa merge; hỏi Claude giải thích lại bằng ví dụ |

**Thứ tự cắt khi trễ:** giao diện đẹp → ô dán CV thật → số cặp dữ liệu (tối thiểu 6 dev, 4 test). Không cắt bộ đo, kiểm tra câu trích, và việc tự giải thích logic.

## Nhịp làm việc

- Đầu tuần (15 phút): kéo 1–3 thẻ sang "Tuần này".
- Mỗi buổi: một thẻ. Cuối buổi ghi 2 dòng vào issue: xong gì, tiếp theo là gì.
- Cuối tuần (20 phút): so với plan, cắt nếu trễ, ghi giờ thật.
- Cuối chu kỳ: nhắn Claude "soạn plan chu kỳ sau". Plan M2, M3 chỉ chia chi tiết lúc đó, vì phụ thuộc số liệu của chu kỳ trước.

## Backlog (chưa hẹn ngày)
Đọc PDF; đặt câu hỏi phỏng vấn cho ý ghi quá trong CV; thêm frontend, tester, mobile; ngành khác.
