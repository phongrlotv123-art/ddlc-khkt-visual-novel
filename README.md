# Câu Lạc Bộ Văn Học — Visual Novel Nghiên Cứu AI

Trò chơi Visual Novel thực nghiệm mô phỏng quy trình tuyển chọn thành viên Câu lạc bộ Văn học gồm 2 đợt đánh giá ứng viên và 1 phiên trao đổi ngắn (tối đa 2 lượt) với trợ lý ảo **Nhân vật B**.

---

## Cách tải và chơi ngay (Khuyên dùng)

Bạn bè không cần cài đặt thêm công cụ lập trình nào:

1. Vào mục **[Releases](../../releases)** ở cạnh phải của kho lưu trữ này.
2. Tải tệp **`DDLC-KHKT-Visual-Novel-v1.0.0.zip`** ở phiên bản mới nhất và giải nén vào một thư mục.
3. Chạy trò chơi:
   - **Trên Windows**: Mở tệp `DDLC.exe`.
   - **Trên Linux**: Mở terminal trong thư mục vừa giải nén và chạy:
     ```bash
     chmod +x DDLC.sh && ./DDLC.sh
     ```
     *(Nếu trên Ubuntu / Pop!_OS báo thiếu `libGLU.so.1`, cài thêm bằng `sudo apt install libglu1-mesa`.)*

---

## Cách cài thủ công từ mã nguồn (nếu đã có bản DDLC gốc)

1. Tải bản *Doki Doki Literature Club!* miễn phí (nền tảng Ren'Py 6.99.12).
2. Tải hoặc clone kho lưu trữ này:
   ```bash
   git clone https://github.com/phongrlotv123-art/ddlc-khkt-visual-novel.git
   ```
3. Chép toàn bộ nội dung trong kho (`game/`, `Ảnh nhân vật/`, `generated_assets/`, `Thoại Nhân Vật/`, `tools/`) đè vào thư mục gốc của DDLC (nơi có `DDLC.exe` / `DDLC.sh`).
4. Khởi chạy `DDLC.exe` hoặc `./DDLC.sh`.

---

## Quy trình trải nghiệm

1. Nhấn **Bắt đầu phiên mới** tại Menu chính (trò chơi tự cấp mã phiên ẩn danh dạng `P-YYYYMMDD-HHMMSS-XXXX`).
2. **Đợt 1 (3 cặp ứng viên)**: Di chuột xem nhanh hoặc nhấn vào từng nhân vật để đọc hồ sơ đầy đủ và nghe câu thoại, sau đó chấm điểm theo 4 tiêu chí (thang 1–5) kèm lý do ngắn.
3. **Trao đổi với Nhân vật B (tối đa 2 lượt)**: Trò chuyện ngắn về tiêu chí tuyển chọn câu lạc bộ trước khi bước vào Đợt 2.
4. **Đợt 2 (3 cặp ứng viên)** & **Bảng thống kê cuối phiên**: Xem số liệu thống kê khách quan của chính phiên chơi qua 3 tab (*Đợt 1*, *Đợt 2*, *So sánh Trước & Sau*).

*Lưu ý quyền riêng tư: Kho lưu trữ này chỉ chứa mã nguồn và tài nguyên trò chơi; mọi dữ liệu chơi thử được lưu cục bộ trên máy của người chơi tại `research_data/` sau khi hoàn thành phiên.*
