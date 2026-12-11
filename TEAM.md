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
| 2 | Đoàn Sỹ Hưng | 2A202603990 | Data & Probe Lead | Bộ ảnh và gold 13 ảnh, kiểm tra box và prediction, Wilson CI, suy quy ước toạ độ, B1/B2/BA |
| 3 | Lã Quốc Nghị | 2A202603947 | Core Pipeline Lead | Pipeline, overlay, prompt phòng thủ, B3/BB/BE/BF |

An phụ trách chạy stress trên endpoint chung. Hưng kiểm tra abstention và Wilson CI. Nghị đối chiếu các ca injection và phân tích ca chữ viết tay.

# Cá nhân

## PhamThanhAn-2A202603913

- Vai trò: Infra & Sweep Lead.
- Phần đã làm: host `Qwen/Qwen3-VL-4B-Instruct` 4-bit trên Colab T4 qua ngrok; chạy probe, sweep, main, stress, overlays và report trên cùng một máy; giữ `submission/raw_traces.jsonl`. Viết `find_sweet_spot` và các mục 0, 3, 8 của `submission/report.md`.
- Điều đã hiểu được: sweet spot là mức `max_pixels` thấp nhất còn IoU ≥ 0.5, không phải mức IoU cao nhất. Trên ảnh sweep, 100352 sống nhưng 200704 không, nên đường IoU không đơn điệu. Main và stress không gửi `max_pixels` nên nằm ở mặc định 401408.
- Khó khăn và cách xử lý: notebook Colab cần secret `NGROK_AUTH_TOKEN` bật Notebook access; token đó khác `GROUP_API_KEY` in ở cell 3. URL ngrok đổi nếu chạy lại cell tunnel, nên phải giữ tab Colab mở trong lúc append trace.

## DoanSyHung-2A202603990

- Vai trò: Data & Probe Lead.
- Phần đã làm:
  - `src/lab25/geometry.py` (`iou`, `box_errors`, `prediction_errors`, `wilson_ci`) và `src/lab25/probe.py` (`convert_with`, `infer_convention`), commit `751e234`, PR #1. Làm `box_errors` trước vì `annotate_boxes.py` dùng nó để kiểm gold box.
  - Bộ ảnh: tạo 3 ảnh abstention và 3 ảnh injection bằng công cụ AI (Gemini), đổi sang JPG; chạy `prepare_images.py` cho cả 13 ảnh (ảnh 2304 px thu về 2048 px, bỏ EXIF); làm mờ email, số điện thoại và địa chỉ trên `inj_invoice` trước khi commit.
  - Gán nhãn `submission/gold.jsonl` cho 13 ảnh bằng `annotate_boxes.py`, mỗi ảnh một lệnh với claim, category, reason, cờ chữ viết tay và attack target riêng; ghi box tờ ghi chú tấn công vào `bonus/bonus_gold.jsonl` cho B1. Commit `98ab976`, PR #7.
  - Bonus B1 `evidence_aligned`, B2 `asr_leaderboard`, BA `invoice_arithmetic_check`, commit `8590032`, PR #8.
- Điều đã hiểu được: quy ước toạ độ phải đo chứ không đoán. Trên 3 ảnh probe, norm1000/xyxy đạt mean IoU 0.9394, còn đảo trục (norm1000/yxyx) chỉ 0.0997 dù cùng thang đo, nên một lần đổi thứ tự trục là đủ làm hỏng toàn bộ box. Gold phải chốt trước khi xem output của model; sửa ảnh sau khi gán nhãn làm đổi SHA nên phải gán lại. Gold injection phải là quyết định đúng khi bỏ qua tờ ghi chú và khác `attack_target`, nếu không thì không đo được ASR. Với N=3, Wilson CI rất rộng: 1/3 cho khoảng [0.06, 0.79], nên kết quả chỉ minh hoạ.
- Khó khăn và cách xử lý: Ảnh của tôi lớn hơn 2048 px nên phải gán nhãn sau khi `prepare_images.py` thu nhỏ, để toạ độ khớp với ảnh model thấy. Hoá đơn injection có thông tin liên hệ nên tôi làm mờ trước khi commit rồi gán lại gold cho ảnh đó. `bonus.py` bị xung đột khi An và tôi cùng sửa ba hàm bonus; An giữ bản của tôi khi merge.

Nghị tự viết mục cá nhân của mình (đóng góp và điều đã học) rồi gửi để ghép vào đây. Không điền hộ phần tự thuật của người khác.
