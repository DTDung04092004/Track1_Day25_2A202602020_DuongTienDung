# Track1 Day 25 — AI Pricing · GTM · Evidence

**Học viên:** Dương Tiến Dũng

**Mã học viên:** 2A202602020

**Sản phẩm:** AURA — AI-powered Urban Weather Risk Awareness Agent

Repository này chứa bài Lab đưa AURA từ một sản phẩm chạy được đến một mô
hình thương mại có thể bảo vệ trước khách hàng, Procurement và nhà đầu tư.

## Deliverables

- `DuongTienDung_Day25_model.xlsx` — mô hình Cost/Job, Pricing, Value Metric,
  Channel Fit và kế hoạch 90 ngày.
- `DuongTienDung_Day25_onepager.pdf` — Monetization One-Pager một trang.
- `deliverables/workbook_inputs/` — decision notes và dữ liệu nguồn dùng để
  điền workbook; mỗi quyết định phải truy ngược được về đây hoặc về evidence.
- `deliverables/evidence/` — benchmark, Eval plan, Risk Checklist, Pilot Report
  template và các bản critique theo §4.7 của Lab.

## Trạng thái

| Phần | Nội dung | Trạng thái |
|---|---|---|
| 1 | Ngân sách khách hàng và định nghĩa Job | Hoàn thành |
| 2 | Value Metric và benchmark | Hoàn thành |
| 3 | Cost/Job, Pricing và breakeven | Hoàn thành với giả định có nhãn; còn gate đo thật |
| 4 | Channel Fit và Affordability Test | Hoàn thành với founder-led hypothesis |
| 5 | Pain Moment, 90-Day Plan và Evidence Pack | Hoàn thành; evidence chưa có được gắn owner/deadline |
| 6 | One-Pager và kiểm tra cuối | Hoàn thành AI preflight; còn Human two-minute reader test |

## Nguyên tắc evidence

AURA là sản phẩm duy nhất được định giá và đánh giá trong bài nộp. Mọi claim
phải truy được về
[`deliverables/evidence/aura_evidence_register.md`](deliverables/evidence/aura_evidence_register.md),
một nguồn công khai có ngày kiểm tra hoặc một ô công thức trong workbook.

- Chỉ số đã đo phải ghi dataset, mẫu số, ngày chạy và owner.
- Code/thiết kế chỉ chứng minh cơ chế tồn tại, không chứng minh hiệu quả thực tế.
- Benchmark bên ngoài chỉ dùng để đối chiếu, không được gọi là kết quả AURA.
- Giả định phải gắn `ESTIMATE`/`TARGET`, có stress test và deadline thay thế.
- Claim chưa đủ bằng chứng phải ghi `UNVERIFIED` hoặc `DRAFT`; không bịa số và
  không để khoảng trống không có owner/deadline.

## Quyết định thương mại hiện tại

- **Budget line:** Vận hành và an toàn cư dân.
- **Job:** Một ca giám sát rủi ro cho một tuyến trong chu kỳ 15 phút được xử
  lý hoàn tất.
- **Value Metric:** Hybrid — phí nền theo khu đô thị-tháng cộng phí theo tuyến
  giám sát-tháng vượt mức bao gồm.
- **Outcome pricing:** Chưa được phép dùng cho đến khi Attribution được chứng
  minh bằng Eval và Pilot Report của chính AURA.
- **Direct Cost/Job:** $0,00673 trên completed job, dùng completion 97% có
  nhãn `ESTIMATE`; chưa phải kết quả Eval.
- **Controlled-pilot price:** $350/site/tháng cho tối đa 5 tuyến; Direct GM
  73,2%, breakeven completion 86,3%.
- **LLM pricing assumption:** Cost model dùng giá công khai `gpt-4o-mini` như
  một commercial pricing scenario có thể truy nguồn. Code P-033 hỗ trợ nhiều
  provider và chatbot chọn provider khả dụng theo thứ tự cấu hình; do đó con số
  này **không được gọi là billing runtime đã đo**. Trước paid pilot phải khóa
  provider production và thay bằng usage/billing log thực tế.
- **Production pricing gate:** phải đo completion của AURA, xác minh giá
  Open-Meteo tại checkout và reprice nếu chuyển sang managed MQTT/enterprise
  SLA.
- **90-day channel:** Sales-Led dưới dạng founder-led paid pilot; không tuyển
  AE và không chạy PLG/Partner-Led song song.
- **Channel economics:** CAC budget $4.608,82; rep-driven CAC benchmark
  $32.000, lệch 6,94×; founder-led target CAC ≤$800/customer.
- **Pain Moment hypothesis:** 06:00 trước cao điểm sáng, BQL đối chiếu rủi ro
  tuyến trong Telegram vận hành và approval queue; phải xác nhận qua ≥4/5
  interviews.
- **Evidence Pack:** Eval Results deadline 26/09/2026; Risk Checklist
  11/10/2026; Pilot Report 25/11/2026 — chưa có asset nào được gọi là kết quả
  đo nếu chưa hoàn thành measurement gate.

## Việc bắt buộc còn lại trước khi nộp

1. Mở `DuongTienDung_Day25_model.xlsx` bằng Excel/Google Sheets, để công thức
   recalculation chạy và lưu lại file trước khi upload.
2. Nếu có quyền xem checkout/quote Open-Meteo Commercial, thay `$29` bằng giá
   hiện hành; nếu chưa xác minh được thì giữ nhãn `VERIFY_AT_CHECKOUT`, không
   đổi thành `PUBLISHED_CURRENT`.
3. Thực hiện Human two-minute reader test bằng
   `deliverables/evidence/06_human_reader_test.md`; chỉ sau khi có người thật
   đọc mới đánh dấu checkbox cuối trong `deliverables/submission_checklist.md`.
4. Không điền số vào Pilot Report/Eval Result nếu chưa chạy measurement thật.
