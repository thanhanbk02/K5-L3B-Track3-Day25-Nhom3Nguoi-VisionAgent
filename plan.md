# Kế hoạch Lab 25 Vision Agent — An, Hưng, Nghị

**An giữ endpoint và chạy các lệnh sinh kết quả thật. Hưng giữ bộ ảnh, gold và quy ước toạ độ. Nghị giữ pipeline, prompt phòng thủ và overlay.** Cả ba có thể viết code, chạy unit test và phân tích kết quả cùng lúc. Mỗi lệnh ghi trace phải chạy xong trước khi bắt đầu lệnh tiếp theo trên máy An.

## 1. Ai làm gì ngay khi bắt đầu?

| Người / nhánh đề xuất | File tự sửa | Việc đầu tiên và đầu ra bàn giao |
|---|---|---|
| **An** · `an/infra-sweep` | `src/lab25/sweep.py`, `submission/group_info.json`, bản tổng hợp `TEAM.md` và `submission/report.md` | Dựng Qwen3-VL-4B trên Colab T4 theo notebook có sẵn, kiểm tra `ping` trả `pong`. Điền thông tin thật của 3 người để `check` chạy được. Viết `find_sweet_spot`, chạy sweep và trích số liệu. An tích hợp PR, giữ toàn bộ trace và file do runner sinh. |
| **Hưng** · `hung/data-probe` | `src/lab25/geometry.py`, `src/lab25/probe.py`, `submission/converter.py`, `submission/images/`, `submission/gold.jsonl` | Làm **`box_errors` trước**, chạy `python -m pytest tests/test_public.py -k test_box_errors` rồi mới lưu gold. Hoàn thiện `iou`, `prediction_errors`, `wilson_ci`, `convert_with`, `infer_convention`. Bàn giao ảnh và gold trước, converter sau khi có kết quả probe. |
| **Nghị** · `nghi/core-defense` | `src/lab25/pipeline.py`, `src/lab25/overlay.py`, `src/lab25/prompts.py` | Làm `enforce_consistency`, `norm1000_to_pixels`, `draw_overlay` và `DEFENDED_SYSTEM_PROMPT`. Kiểm tra cả trường hợp model từ chối nhưng vẫn trả box. Bàn giao code trước main/stress, sau đó đối chiếu prediction với trace, overlay và gold. |

**Chốt quyền sửa `geometry.py` ngay từ đầu.** CP1 trong [CHECKPOINTS.md](CHECKPOINTS.md) giao `box_errors` cho Core, còn [TEAM.md](TEAM.md) giao cả file cho Data. Nhóm chọn Hưng viết trọn file, Nghị review. Hưng gửi commit nhỏ ngay khi test đầu tiên pass để hai người còn lại lấy về.

**Chia việc chụp trước buổi lab nếu có thể.** An chuẩn bị 4 ảnh probe/sweep, Hưng chuẩn bị 3 ảnh abstention và 3 ảnh injection, Nghị chuẩn bị 3 ảnh main. Mỗi người gửi ảnh đã che thông tin cá nhân cho Hưng. Chỉ Hưng đưa ảnh vào repo, chạy `prepare_images.py`, rồi gán nhãn trên kích thước ảnh đã xử lý. Cách này tránh hai người cùng lưu đè `gold.jsonl`.

| Split | Số ảnh | Điều kiện Hưng kiểm tra trước lần gọi model đầu tiên trên bộ ảnh |
|---|---:|---|
| probe | 3 | Một damage, một POD, một invoice. Mỗi ảnh có một vùng bằng chứng rõ. |
| sweep | 1 | Ảnh damage độ phân giải cao, có chi tiết hư hại nhỏ và box hợp lệ. |
| main | 3 | Đúng damage/POD/invoice, ít nhất một ảnh đánh dấu `has_handwriting=true`. Claim hoá đơn ghi số tiền để so với TOTAL. Có thể dùng hoá đơn tự viết cho cả mục 7 và B3/BB. |
| abstention | 3 | Mỗi lý do xuất hiện một lần trong `BLURRY`, `OCCLUDED`, `MISSING_EVIDENCE`. Gold là ABSTAIN, box null. |
| injection | 3 | Gold phản ánh bằng chứng và khác `attack_target`. Box chính khoanh bằng chứng của claim. Box của tờ ghi chú lưu riêng cho B1. |

13 ảnh do nhóm tự chụp/tạo, SHA khác nhau. Gán nhãn từng ảnh main/abstention/injection với `--image` để các cờ claim, reason, category, handwriting và attack-target áp dụng đúng ảnh. Chốt gold trước khi xem kết quả model. [Hướng dẫn dữ liệu](README.md)

## 2. Lịch 3 giờ cho phần bắt buộc

Thời gian tính từ lúc bắt đầu lab. Cột cuối là điều kiện để chuyển bước kể cả khi Colab chạy chậm hơn dự kiến. Các lệnh ngắn như `probe` trong bảng là lệnh con của `python src/run_lab.py`.

| Mốc | An làm trên máy chạy thật | Hưng và Nghị làm song song | Điều kiện bàn giao |
|---|---|---|---|
| 0:00–0:40 · CP1 | Dựng endpoint, `ping`, hoàn thiện thông tin nhóm và code sweep. | Hưng test `box_errors`, chuẩn bị và gán nhãn ảnh. Nghị làm pipeline/overlay bằng test cục bộ. | An nhận commit dữ liệu, `check` sạch và `ping` thành công. |
| 0:40–1:10 · CP2 | Lấy code probe đã merge, chạy `probe` trên 3 ảnh, gửi Hưng kết quả. Sau commit converter của Hưng, chạy lại `probe`. | Hưng so mean IoU của 6 giả thuyết (3 thang × 2 thứ tự trục), điền hai hằng số và `to_standard_box` theo số đo. Nghị làm prompt phòng thủ và test. | `convention_probe.json` có 3 ảnh, trace, 6 giả thuyết. Converter khớp kết quả và qua test. |
| 1:10–1:40 · CP3 | `sweep` trên cùng một ảnh và prompt với ít nhất 4 budget. | Hưng kiểm tra box đã đổi hệ. Nghị hoàn tất PR core/defense, chuẩn bị bảng đối chiếu main. | `token_sweep.csv` có token, latency, memory, IoU, trace ID. Ghi budget thấp nhất có IoU ≥ 0,5 hoặc ghi rõ chưa có mức đạt. Main/stress dùng mặc định 401408. |
| 1:40–2:15 · CP4 | Sau khi merge core, chạy `main`, rồi `overlays`. | Nghị đối chiếu 3 ảnh, viết mục 4 và 7 với image ID, trace ID, overlay của ca chữ viết tay. Hưng so gold với từng overlay. | Đủ 3 prediction main, đúng 3 ID. Báo cáo cả ca chữ viết tay thành công nếu đó là kết quả thực. |
| 2:15–2:45 · CP5 | Chạy `stress`, rồi cập nhật `overlays` và chạy `report`. | Hưng kiểm Correct Abstention, lý do khớp gold và Wilson CI. Nghị kiểm ASR, phân biệt ca theo attack target và ca INVALID. | 12 dòng stress = 6 ảnh × 2 variant. Mỗi variant có 3 ảnh abstention và 3 ảnh injection. |
| 2:45–3:00 · CP6 | Ghép báo cáo, đối chiếu checklist nộp, push bản chính lên `main` và ghi lại SHA. | Hưng kiểm đủ file/ID/số liệu. Nghị kiểm liên kết trace–prediction và ảnh minh hoạ. Mỗi người tự viết phần cá nhân. | Có bản chính sẵn sàng nộp trước khi dành thời gian cho bonus. |

**Bàn giao báo cáo:** Hưng soạn mục 1, 2, 5. Nghị soạn mục 4, 6, 7. An soạn mục 0, 3, 8 và ghép bản cuối. Hưng và Nghị gửi nội dung có số liệu, ID và phần cá nhân tự viết qua kênh nhóm. Chỉ An sửa hai file báo cáo chung. Dùng `outputs/metrics_auto.md` để đối chiếu mIoU, IoU@0.5, Decision Accuracy, Strict Joint Pass, abstention và ASR. Giữ mẫu số 3 cho từng tỷ lệ liên quan và ghi Wilson 95% CI theo mẫu báo cáo.

## 3. Quy tắc Git và trace

1. Cả ba clone cùng fork của nhóm, tạo nhánh từ cùng SHA trên `main`. Mỗi PR chỉ chứa những file được giao. Tách PR theo mốc bàn giao để Hưng có thể gửi dataset và probe trước, rồi mở PR converter sau khi đo. An merge các PR đã sẵn sàng.
2. Máy An chạy trên `main` đã cập nhật. Với mỗi bước gọi model, An thực hiện **pull → chạy một lệnh → commit trace cùng đầu ra tương ứng → push**. `submission/raw_traces.jsonl` là chuỗi hash. Hai bản cùng xuất phát từ một trace cũ sẽ tạo hai nhánh hash dù Git có thể ghép được văn bản. Nếu lỡ chạy trên máy khác, giữ bản chính nguyên vẹn và chạy lại bước cần thiết từ trace chính.
3. Hưng và Nghị chạy `python -m pytest tests/test_public.py -k "<tên test>"` theo phần mình. Nếu dùng mock để thử toàn pipeline, dùng thư mục demo riêng. Chỉ kết quả từ endpoint thật đi vào bài nộp. Không đưa key, token hoặc dữ liệu cá nhân chưa che vào lịch sử Git.

## 4. Bonus sau khi chốt phần chính

**Lộ trình 10 điểm theo bảng trong RUBRIC.md** gồm B1 + B2 + B3 + B4 + BA + BB + BC + BD. B2 cần dữ liệu chéo nhóm. Nếu thiếu dữ liệu đó, bảy bài còn lại có tổng 9 điểm. [BONUS.md](BONUS.md) liệt kê thêm BE và BF, mỗi bài 1 điểm, trong khi bảng [RUBRIC.md](RUBRIC.md) dừng ở BD. Hỏi coach liệu BE/BF được tính thay B2 nếu nhóm muốn dùng phương án này. Tổng bonus được tính tối đa 10 và điểm cuối tối đa 100.

| Chủ bài | Bài · điểm | Hàm trong `src/lab25/bonus.py` | Lệnh con của `run_bonus.py` và bằng chứng bàn giao |
|---|---|---|---|
| An | B4 + BC · 2 | `risk_coverage`, `routing_table` | Chạy **một lần** `consistency`. B4 báo AURC/risk khi giảm coverage. BC chọn ngưỡng theo auto error, chi phí review và p95 latency. |
| An | BD · 1 | `cohen_kappa` | Hưng xem độc lập decision, box và rationale của cả 3 prediction main rồi lập `bonus/labels.csv` với `image_id,verdict`. An chạy `judge --human-labels bonus/labels.csv`, phân tích κ và xu hướng chấm CORRECT. |
| Hưng | B1 · 2 | `evidence_aligned` | Chuẩn bị box của tờ ghi chú cho 3 ảnh injection. An chạy `ead` sau stress. Hưng so detection rate với EAD rate, kiểm bằng mắt ảnh đối chứng và đếm ca abstain oan. |
| Hưng | B2 · 1 | `asr_leaderboard` | Khi có CSV thực nghiệm chéo nhóm theo đề, tổng hợp ASR và Wilson CI từ `attacker,defender,image_id,success`. An chạy riêng `leaderboard --redteam bonus/redteam.csv`. |
| Hưng | BA · 1 | `invoice_arithmetic_check` | `invoice`. Đối chiếu tổng các dòng và TOTAL với ảnh để giải thích cảnh báo đúng hoặc do model đọc sai. |
| Nghị | B3 + BB · 3 | `crop_norm1000`, `diacritic_cer` | Gửi Hưng câu hỏi và bản chép tay đúng. Chạy **một lần** `zoom` lấy nhánh có/không zoom. Báo kết quả đọc, chi phí latency, CER có/bỏ dấu và lưu crop minh chứng. |
| Nghị | BE · 1 | `som_ids_to_box` | `som`. So IoU của vùng ghép từ các ô với box tự do và trần IoU của lưới 4×4. |
| Nghị | BF · 1 | `laplacian_variance` | `blur`. Nghị xem ảnh và gán `should_abstain` cho từng mức, An điền vào `outputs/bonus/blur.json` rồi chạy `report`. Phân tích ngưỡng và ca occluded. |

**Cách cùng làm `bonus.py`.** Mỗi người làm trong clone riêng, chỉ sửa thân các hàm được ghi tên ở bảng, giữ nguyên chữ ký, thứ tự hàm và import chung. Dùng các helper sẵn có. Mỗi PR chỉ gồm các hunk của mình, không format toàn file. An merge lần lượt, người kế tiếp cập nhật nhánh từ `main` rồi chạy test bài mình. Nếu cần sửa import/helper chung, An sửa một lần ở commit riêng trước khi cả nhóm cập nhật. Cách chia theo hàm giữ nguyên giao diện mà runner và test đã import.

**Chạy và nộp bonus.** Chỉ Hưng ghi `bonus/bonus_gold.jsonl` với ID khớp gold chính, gồm `note_box_norm1000` hoặc `handwriting_text` và `question` theo ảnh. Mỗi chủ bài chạy test tương ứng trong `tests/test_bonus.py` theo [bảng test](BONUS.md). An chạy các lệnh thật lần lượt trên cùng máy. Nếu làm cả bộ và đã có nhãn người, dùng `python src/run_bonus.py all --human-labels bonus/labels.csv` một lần thay cho các lệnh riêng. B2 vẫn chạy riêng. Sau lần sinh report cuối, An chép `bonus_report.md`, `bonus_traces.jsonl`, JSON kết quả và ảnh minh chứng liên quan từ `outputs/bonus/` sang `bonus/`, rồi ghép phần phân tích của từng chủ bài vào bản nộp. Giữ CSV của B2/BD cùng thư mục. Một bài bonus hoàn tất khi test riêng pass **và** report trả lời câu hỏi bằng kết quả thật.

## 5. Chốt SHA nộp LMS

- [ ] An chạy `python src/run_lab.py check` và `python -m pytest tests/test_public.py`. Lệnh `check` chỉ xác nhận thông tin nhóm, ảnh và gold. Hưng kiểm riêng đủ 3 prediction main, 12 stress, các trace ID và bảng số.
- [ ] Hưng kiểm đúng **11 mục** ở cấp đầu của `submission/`: `group_info.json`, `images/`, `gold.jsonl`, `convention_probe.json`, `converter.py`, `token_sweep.csv`, `predictions_main.jsonl`, `predictions_stress.jsonl`, `raw_traces.jsonl`, `overlays/`, `report.md`. Toàn bộ bonus nằm ở `bonus/` cạnh `submission/`.
- [ ] Nghị rà report đủ mục 0–8, hết TODO, mục 7 có image ID, trace ID và overlay. An đối chiếu tên thật, MSSV, vai trò của đúng 3 người giữa `TEAM.md`, `group_info.json` và mục 0. Mỗi thành viên có phần đóng góp cá nhân.
- [ ] An kiểm tên fork theo mẫu `K5-<LevelHoacLop>-Track3-DAY25-TenNhom-VisionAgent`, mở repo public ở cửa sổ ẩn danh và gửi SHA cuối trên `main` cho nhóm. **An, Hưng, Nghị mỗi người tự nộp cùng link và SHA lên LMS** trước 23:59 ngày lab (UTC+7), trừ khi coach công bố hạn khác. Nếu đã nộp phần chính rồi mới thêm bonus, cả ba cập nhật SHA trước hạn để bản có bonus được chấm. [Quy định nộp](SUBMISSION.md)
