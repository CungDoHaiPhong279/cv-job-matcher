# Hướng dẫn chạy và quy trình làm việc

Mọi lệnh chạy bằng PowerShell trong `C:\cv-job-matcher`.

## Cài lần đầu

Cần Python 3.11 và Git.

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

`.venv` là thư mục thư viện riêng của dự án, không commit. Khi `requirements.txt` thay đổi thì chạy lại lệnh thứ hai.

## Chạy

| Việc | Lệnh |
|---|---|
| Chạy mọi test | `.\.venv\Scripts\python.exe -m pytest` |
| Chạy một file test | `.\.venv\Scripts\python.exe -m pytest tests/test_smoke.py` |
| Xem tên từng test | `.\.venv\Scripts\python.exe -m pytest -v` |

Chưa có lệnh chấm CV. Lệnh đó được thêm ở task 1.6.

## Một task đi qua 6 bước

| Bước | Ai làm | Việc |
|---|---|---|
| 1. Bắt đầu | Bạn | Kéo thẻ sang "Đang làm", tạo nhánh từ `main` mới nhất |
| 2. Viết code | Claude | Viết test và code, chạy thử, giải thích logic. Không commit |
| 3. Nghiệm thu | Bạn | Làm theo danh sách bên dưới |
| 4. Đưa lên | Bạn | Commit, push, mở PR, kéo thẻ sang "Chờ soát" |
| 5. Soát | Claude, bạn | Claude xem CI và câu trả lời "Tự hỏi". Cần sửa thì commit thêm vào cùng nhánh, PR tự cập nhật |
| 6. Kết thúc | Bạn | CI xanh thì merge, xóa nhánh, kéo `main` về |

Mỗi lúc chỉ làm một task.

### Bước 1: tạo nhánh

```powershell
git switch main
git pull
git switch -c feat/6-scoring
```

Tên nhánh gồm loại việc, số issue và tên ngắn. Loại: `feat` (tính năng), `chore` (dựng khung), `docs` (tài liệu), `data` (dữ liệu), `exp` (thí nghiệm).

### Bước 3: nghiệm thu

1. Chạy mọi test, dòng cuối phải là `... passed`, không có `failed`.
2. Mở issue, so từng dòng trong "Xong khi" với kết quả thật.
3. Chọn một dòng trong bảng "Phải đúng" của plan, tìm test tương ứng và đọc xem nó kiểm tra gì.
4. Thử một trường hợp do bạn tự nghĩ ra. Kết quả lạ thì báo Claude.
5. Tự nói lại trong 2 phút: dữ liệu vào là gì, qua những bước nào, ra cái gì.

Chưa làm được mục 5 thì chưa commit, hỏi Claude giải thích lại.

### Bước 4: commit và push

```powershell
git status
git add <các file của task>
git diff --staged --stat
git commit -m "feat: tinh diem khop"
git push -u origin feat/6-scoring
```

- `git add` ghi rõ tên file, không dùng `git add .`, để không lẫn file ngoài ý muốn.
- `git diff --staged --stat` cho xem lại những file sắp commit.
- `-u` chỉ cần ở lần push đầu của nhánh. Những lần sau gõ `git push`.
- Mô tả PR có dòng `Closes #<số issue>` để issue tự đóng khi merge.

### Bước 6: sau khi merge

Bấm **Delete branch** trên trang PR, rồi:

```powershell
git switch main
git pull
git branch -d feat/6-scoring
```

## Không được làm

- Commit `.env` hoặc API key.
- Gửi CV thật tới Gemini khi dùng khóa miễn phí.
- Nhờ AI gắn nhãn dữ liệu.
- Merge khi CI đỏ.

## Lỗi hay gặp

| Thấy | Nghĩa là | Cách xử lý |
|---|---|---|
| `No module named 'cvmatch'` | pytest không tìm thấy thư mục `src` | Kiểm tra đang đứng ở thư mục gốc và `pytest.ini` có `pythonpath = src` |
| `No module named pytest` | Đang dùng nhầm Python, hoặc chưa cài thư viện | Dùng đủ đường dẫn `.\.venv\Scripts\python.exe`; cài lại từ `requirements.txt` |
| Push lên `main` bị từ chối | `main` bắt buộc đi qua PR | Tạo nhánh, push nhánh đó, mở PR |
| `has no upstream branch` | Nhánh chưa được nối với GitHub | `git push -u origin <tên nhánh>` |
| CI đỏ, máy mình xanh | Thường là quên commit file, hoặc thiếu thư viện trong `requirements.txt` | Tab **Checks** trong PR, mở bước có dấu ✗ và đọc lỗi cuối cùng |
| `CONFLICT` | Hai nhánh sửa cùng một chỗ | Chưa commit gì thêm, hỏi Claude |
