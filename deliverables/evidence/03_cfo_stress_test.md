# Phản biện CFO — Cost/Job Stress Test

**Ngày chạy:** 27/08/2026

**Prompt:** Lab §4.7.1 — Cost/Job Stress Test

**Phạm vi:** AURA controlled pilot, 1 site, tối đa 5 tuyến

Tài liệu này ghi lại kết quả phản biện và quyết định `ACCEPT`, `PARTIAL` hoặc
`REJECT`. Đây là audit trail của việc dùng AI để critique; con số cuối vẫn do
người làm bài kiểm tra và chịu trách nhiệm.

## 1. Missing cost categories

| Phản biện | Quyết định | Hành động trong model |
|---|---|---|
| Không được chỉ tính token; cần weather API, compute/database, MQTT, logging/backups | `ACCEPT` | Đã cộng Open-Meteo $29, Render $13, Mosquitto $3 và reserve $5 |
| Free weather/MQTT test endpoint không đủ cho sản phẩm thương mại | `ACCEPT` | Không dùng Open-Meteo Free; ghi `VERIFY_AT_CHECKOUT`; managed MQTT thành stress case |
| Egress, storage growth và observability có thể cao hơn reserve | `PARTIAL` | Pilot dùng reserve $5; bắt buộc thay bằng hóa đơn sau 30 ngày, không tuyên bố production-ready |
| Cần cộng STT/TTS, vector DB và SMS | `REJECT_FOR_CURRENT_SCOPE` | MVP text-only, không dùng vector DB/SMS; giữ $0 kèm lý do và reopen trigger |
| Mọi ca incomplete đều cần người xử lý | `REJECT_FOR_BASE` | Variant A chỉ review mẫu 10%; vẫn chạy stress case nếu 100% incomplete cần người |
| BQL approval phải tính vào COGS AURA | `REJECT_FOR_VARIANT_A` | BQL là lao động phía khách; internal QA, triage và support của AURA vẫn được tính |

## 2. Denominator check

```text
Attempted jobs = 5 × 96 × 30 = 14.400
Completed jobs = 14.400 × 97% = 13.968

Đúng: $93,954632 / 13.968 = $0,006726/job
Sai:  $93,954632 / 14.400 = $0,006525/job
```

Model dùng completed jobs. Chia theo attempted jobs sẽ ghi thấp Cost/Job
khoảng 3,1% tại base case.

## 3. Token math audit

```text
2.000 cached input × $0,075/1M = $0,00015
3.000 fresh input  × $0,15/1M  = $0,00045
  450 output       × $0,60/1M  = $0,00027
Cost/call                           $0,00087
420 calls/tháng                     $0,36540
Retry 8%                            $0,029232
```

Không cache: $0,42840/tháng. Tiết kiệm 14,7%, không phải 38%. `ACCEPT` yêu
cầu ghi cached tokens là estimate cho đến khi có API log. `REJECT` Batch cho
chat/cảnh báo realtime; `ACCEPT` Batch như tối ưu riêng cho eval/backtest.

## 4. Price volatility

| Input | Rủi ro | Quyết định |
|---|---|---|
| OpenAI GPT-4o mini | Giá có thể đổi, nhưng token cost hiện không phải cost driver | Ghi ngày 27/08/2026; audit lại trước hợp đồng |
| Open-Meteo $29 | Trang hiện hành không hiện số checkout trong nội dung truy cập | `ACCEPT`: gắn `VERIFY_AT_CHECKOUT`; stress Professional $99 |
| Render $13 snapshot | Bandwidth/storage có thể vượt bundle | `ACCEPT`: reserve và thay bằng bill pilot |
| Mosquitto self-host $3 | Không tương đương enterprise SLA | `ACCEPT`: chỉ dùng cho controlled pilot; stress HiveMQ $248,20 |

## 5. Breakeven sensitivity

Với `C(r) = 80,994632 + 14.400 × (1-r) × 0,03`, giá $350 và GM target
60%, completion tối thiểu là **86,34%**. Bảng 50–97% nằm trong
[`../model_data/03_sensitivity.csv`](../model_data/03_sensitivity.csv).

Kết luận phản biện: mức 97% hiện tại chỉ là `ESTIMATE`. `ACCEPT` measurement
gate: không ký pricing như mô hình đã được chứng minh trước khi replay/pilot
log xác nhận completion theo đúng định nghĩa completed job.

## 6. The one number that kills the model

**Realizable ARPU** là biến duy nhất trong base case mà sai 2× sẽ làm model
gãy ngay: ở $175/tháng, direct GM chỉ 46,3% và giá thấp hơn 3× direct floor.
Biến kiến trúc nguy hiểm nhất là managed MQTT; thay $3 self-host bằng HiveMQ
Starter khoảng $248,20/tháng làm GM ở giá $350 còn khoảng 3,1%.

## 7. Kết quả áp dụng critique

- `ACCEPT`: thêm đủ infra, retry, QA, triage, support và overhead.
- `ACCEPT`: tách direct GM khỏi full-loaded contribution, không giấu overhead.
- `ACCEPT`: ghi ngày và độ chắc chắn cho từng giá.
- `ACCEPT`: sensitivity 50/60/70/80/90/97% và stress vendor tier.
- `PARTIAL`: self-host MQTT chỉ hợp lệ cho pilot không hứa enterprise SLA.
- `REJECT`: cộng chi phí không tồn tại trong scope hiện tại chỉ để làm model
  “trông thực tế”; thay vào đó giữ $0 có lý do và trigger mở lại.
