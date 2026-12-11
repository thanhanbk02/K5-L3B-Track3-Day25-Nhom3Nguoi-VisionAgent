# TEAM — Lab 25 Vision Agent

- **Tên nhóm:** Nhom3Nguoi
- **Level/lớp:** L3B
- **Link repo nhóm:** https://github.com/thanhanbk02/K5-L3B-Track3-Day25-Nhom3Nguoi-VisionAgent

> Thông tin thành viên ở đây phải khớp `submission/group_info.json` và mục 0 của `submission/report.md` (họ tên, MSSV, vai trò).
> Repo là public: chỉ ghi họ tên và MSSV, **không** ghi số điện thoại, email, địa chỉ.

# Thành viên

| STT | Họ và tên | MSSV | Vai trò | Đóng góp chính |
|---|---|---|---|---|
| 1 | Phạm Thanh An | 2A202603913 | Infra & Sweep Lead | Token sweep, tích hợp PR, B4/BC/BD |
| 2 | Đoàn Sỹ Hưng | 2A202603990 | Data & Probe Lead | Kiểm tra box và prediction, Wilson CI, suy quy ước toạ độ |
| 3 | Lã Quốc Nghị | 2A202603947 | Core Pipeline Lead | Pipeline, overlay, prompt phòng thủ, B3/BB/BE/BF |

An phụ trách chạy stress trên endpoint chung. Hưng kiểm tra abstention và Wilson CI. Nghị đối chiếu các ca injection và phân tích ca chữ viết tay.

# Cá nhân

## PhamThanhAn-2A202603913

- Vai trò: Infra & Sweep Lead.
- Phần đã làm: host `Qwen/Qwen3-VL-4B-Instruct` 4-bit trên Colab T4 qua ngrok; chạy probe, sweep, main, stress, overlays và report trên cùng một máy; giữ `submission/raw_traces.jsonl`. Viết `find_sweet_spot` và các mục 0, 3, 8 của `submission/report.md`.
- Điều đã hiểu được: sweet spot là mức `max_pixels` thấp nhất còn IoU ≥ 0.5, không phải mức IoU cao nhất. Trên ảnh sweep, 100352 sống nhưng 200704 không, nên đường IoU không đơn điệu. Main và stress không gửi `max_pixels` nên nằm ở mặc định 401408.
- Khó khăn và cách xử lý: notebook Colab cần secret `NGROK_AUTH_TOKEN` bật Notebook access; token đó khác `GROUP_API_KEY` in ở cell 3. URL ngrok đổi nếu chạy lại cell tunnel, nên phải giữ tab Colab mở trong lúc append trace.

Hưng và Nghị tự viết mục cá nhân của mình (đóng góp và điều đã học) rồi gửi để ghép vào đây. Không điền hộ phần tự thuật của hai người.
