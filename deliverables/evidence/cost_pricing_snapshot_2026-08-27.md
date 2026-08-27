# Cost and Pricing Source Snapshot

**Ngày kiểm tra:** 27/08/2026

**Người kiểm tra:** Dương Tiến Dũng

**Tỷ giá dùng trong model:** 26.000 VND/USD — đây là quy ước của Lab, không
được trình bày như tỷ giá giao ngay của ngân hàng.

## 1. OpenAI GPT-4o mini

| Trường | Giá |
|---|---:|
| Input | $0,15 / 1M token |
| Cached input | $0,075 / 1M token |
| Output | $0,60 / 1M token |
| Nguồn | https://developers.openai.com/api/docs/models/gpt-4o-mini |
| Ngày kiểm tra | 27/08/2026 |

Evidence `AURA-CODE-001` xác nhận settings có default `gpt-4o-mini`, nhưng
`chat_agent` hỗ trợ nhiều provider và chọn provider khả dụng theo thứ tự cấu
hình. Vì vậy bảng giá GPT-4o mini trong Day25 được dùng như **commercial
pricing scenario có nguồn công khai**, không phải claim rằng runtime hiện tại
đã phát sinh OpenAI billing. Trước paid pilot phải khóa production provider và
thay token/call/retry estimate bằng usage/billing log thật. Prompt caching chỉ
được ghi nhận khi API log thực tế có `cached_tokens`; không mặc định toàn bộ
system prompt đều cache.

## 2. Open-Meteo

| Trường | Ghi nhận |
|---|---|
| Free API | Chỉ dành cho non-commercial; không có uptime guarantee |
| Commercial API | Fixed monthly subscription, commercial licence, customer endpoint và 99,9% uptime target |
| Standard volume | 1M calls/tháng |
| Professional volume | 5M calls/tháng; cần cho historical/ensemble và một số API nâng cao |
| Nguồn hiện hành | https://open-meteo.com/en/pricing |
| Terms | https://open-meteo.com/en/terms |
| Ngày kiểm tra | 27/08/2026 |

Trang giá hiện hành xác nhận packaging và commercial licence nhưng phần nội
dung truy cập được không hiển thị số tiền checkout. Công bố chính thức trước
đây của Open-Meteo ghi Standard $29/tháng và Professional $99/tháng:
https://openmeteo.substack.com/p/api-subscriptions-for-commercial.

Quy tắc dùng trong model:

- Base case dùng **$29/tháng** với nhãn `VERIFY_AT_CHECKOUT`.
- Stress case dùng **$99/tháng**.
- Không được dùng Free API $0 cho sản phẩm bán thương mại.
- Trước bản nộp cuối phải mở customer portal hoặc nhận quote và thay số nếu
  giá checkout khác.

## 3. Render

Phương án triển khai AURA chọn Render/Railway. Bài viết chính thức của Render ghi
cost snapshot tháng 07/2026: always-on Starter web service cộng Basic 256 MB
Postgres khoảng **$13/tháng**, trước bandwidth và storage tăng thêm.

- Nguồn: https://render.com/articles/how-much-does-cloud-application-hosting-cost-for-small-businesses
- Trang giá: https://render.com/pricing
- Ngày kiểm tra: 27/08/2026

Base case dùng $13/tháng và thêm reserve riêng cho logging/backups. Free tier
không dùng cho production vì có spin-down và giới hạn được chính Render cảnh
báo trong tài liệu.

## 4. Database alternative — Supabase

Nếu không dùng Render Postgres, Supabase công bố:

- Pro: $25/tháng.
- 8 GB database disk nằm trong Pro, sau đó $0,125/GB.
- 250 GB egress nằm trong Pro, sau đó $0,09/GB.

Nguồn: https://supabase.com/pricing — kiểm tra 27/08/2026.

Base case không cộng Supabase vì đã dùng Render Postgres. Cộng cả hai sẽ tính
trùng database. Supabase chỉ là phương án thay thế.

## 5. MQTT

Evidence `AURA-CODE-002` ghi endpoint MQTT thử nghiệm, không phù hợp để hứa SLA production.
Hai kịch bản được giữ riêng:

| Kịch bản | Chi phí model | Ý nghĩa |
|---|---:|---|
| Pilot self-host Mosquitto | $3/tháng `ESTIMATE` | Incremental compute/backup trên hạ tầng pilot; chưa có HA/SLA |
| HiveMQ Cloud Starter | $0,34/giờ + $0,80/1M message | Dedicated MQTT, 99,95% uptime SLA |

Ở 730 giờ/tháng, HiveMQ Starter có fixed compute khoảng **$248,20/tháng**
trước message charges.

Nguồn: https://www.hivemq.com/products/mqtt-cloud-broker/ — kiểm tra
27/08/2026.

Đây là stress case quan trọng nhất: chuyển từ pilot self-host sang managed
MQTT mà không đổi giá bán làm Gross Margin giảm mạnh.

## 6. Khoản bằng 0 có lý do

| Khoản | Base case | Lý do |
|---|---:|---|
| Speech STT/TTS | $0 | AURA MVP là web/Telegram text, chưa có voice |
| Telegram API | $0 | Bot API không thu phí theo message trong phạm vi MVP; SMS/voice không nằm trong package |
| Vector DB | $0 | Technical Design đã bỏ vector database, dùng direct knowledge/tool calling |
| LLM alert generation | $0 | `comms_node` dùng deterministic fallback khi không inject generator; chatbot vẫn có LLM cost riêng |
| BQL Directive approval | $0 COGS | Variant A: khách hàng chịu thời gian phê duyệt; internal QA/support của AURA vẫn được tính |

Các khoản $0 này phải được xem lại nếu scope thay đổi. Đặc biệt, bật voice,
SMS, vector search hoặc managed alert generation sẽ tạo cost category mới.
