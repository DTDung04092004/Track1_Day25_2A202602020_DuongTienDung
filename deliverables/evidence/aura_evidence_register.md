# AURA Evidence Register

**Ngày chốt:** 27/08/2026

**Owner:** Dương Tiến Dũng

## 1. Nguyên tắc evidence

Mọi claim trong workbook và One-Pager phải truy được về một Evidence ID trong
bảng này hoặc một ô công thức trong workbook. Evidence được phân loại theo độ
chắc chắn, không theo mức độ “nghe thuyết phục”.

| Trạng thái | Được phép dùng để làm gì |
|---|---|
| `MEASURED_AURA` | Claim kết quả đã đo của AURA; phải có dataset, ngày chạy, mẫu số và owner |
| `VERIFIED_CODE` | Claim về hành vi đã tồn tại trong code/config; không thay thế kết quả production |
| `PRODUCT_DECISION` | Scope hoặc quy tắc đã chốt trong PRD/Technical Design; không phải kết quả đạt được |
| `PUBLISHED_EXTERNAL` | Giá/benchmark bên ngoài có URL và ngày kiểm tra; không phải hiệu suất AURA |
| `MODEL_ESTIMATE` | Giả định phục vụ tính toán; bắt buộc có công thức và replacement deadline |
| `PLANNED_EVIDENCE` | Tài sản sẽ tạo trong eval/pilot; không được viết ở thì đã hoàn thành |

Quy tắc bắt buộc:

1. Chỉ `MEASURED_AURA` được dùng để tuyên bố accuracy, completion, lead time,
   tiết kiệm hoặc tác động khách hàng.
2. `VERIFIED_CODE` chứng minh cơ chế tồn tại, không chứng minh cơ chế hoạt động
   tốt ngoài production.
3. Benchmark và bài thực hành khác chỉ cung cấp phương pháp; tuyệt đối không
   chuyển số liệu của sản phẩm khác thành kết quả AURA.
4. Mọi `MODEL_ESTIMATE` phải có owner, ngày thay thế và stress case.
5. Claim chưa đủ bằng chứng phải ghi `UNVERIFIED`, `ESTIMATE`, `TARGET` hoặc
   `DRAFT`; để trống hoặc bịa số đều không được chấp nhận.

## 2. Product và code evidence

| Evidence ID | Nguồn logic | Claim được phép dùng | Trạng thái | Giới hạn |
|---|---|---|---|---|
| `AURA-PROD-001` | AURA PRD, §1–§4 và §7 | Hai vai trò cư dân/BQL; bài toán rủi ro theo tuyến; mục tiêu lead time 30–60 phút | `PRODUCT_DECISION` | 30–60 phút là target, chưa phải kết quả pilot |
| `AURA-PROD-002` | AURA PRD, alert workflow | Advisory tự phát; Directive cần BQL phê duyệt hoặc hạ cấp an toàn sau timeout | `PRODUCT_DECISION` | Cần trace pilot để chứng minh reliability |
| `AURA-TECH-001` | AURA Technical Design, architecture và operations | Scheduled monitoring; Open-Meteo/MQTT; audit/correlation; approval state | `PRODUCT_DECISION` | Thiết kế không thay thế production evidence |
| `AURA-MVP-001` | AURA MVP Plan, scope | Pilot 5–8 tuyến; giao diện web và Telegram | `PRODUCT_DECISION` | Không bao gồm voice, SMS hoặc enterprise HA |
| `AURA-CODE-001` | AURA runtime/provider configuration | Settings có default `gpt-4o-mini`, nhưng chat workflow hỗ trợ nhiều provider và ưu tiên provider khả dụng theo thứ tự cấu hình | `VERIFIED_CODE` | Không được suy ra billing runtime chỉ từ default setting; Cost model phải ghi provider pricing scenario và thay bằng billing log khi pilot |
| `AURA-CODE-002` | AURA application settings | Scheduler 900 giây; endpoint weather và MQTT được cấu hình | `VERIFIED_CODE` | Endpoint test không đủ để hứa SLA thương mại |
| `AURA-CODE-003` | AURA communications workflow | Có retry/fallback; base alert path có thể dùng deterministic output | `VERIFIED_CODE` | Retry rate thực tế chưa đo |
| `AURA-EVAL-001` | AURA eval status review | Chưa có commercial eval/pilot report đủ để chứng minh outcome | `PLANNED_EVIDENCE` | Completion 97% hiện chỉ là model estimate |

## 3. Commercial evidence

| Evidence ID | Artefact | Trạng thái | Dùng cho |
|---|---|---|---|
| `PRICE-001` | `cost_pricing_snapshot_2026-08-27.md` | `PUBLISHED_EXTERNAL` | Giá API/infra và ngày kiểm tra |
| `VALUE-001` | `benchmark_snapshot_2026-08-27.md` | `PUBLISHED_EXTERNAL` | Benchmark Value Metric |
| `GTM-001` | `channel_benchmark_snapshot_2026-08-27.md` | `PUBLISHED_EXTERNAL` | CAC payback, AE heuristic và funnel benchmark |
| `MODEL-001` | `03_cost_model.csv` | `MODEL_ESTIMATE` + `DERIVED` | Cost/Job, giá, GM, breakeven completion |
| `MODEL-002` | `04_channel_fit.csv` | `MODEL_ESTIMATE` + `DERIVED` | CAC budget, deal velocity và channel affordability |
| `EVAL-PLAN-001` | `05_eval_plan.md` | `PLANNED_EVIDENCE` | Cách tạo Eval Results của AURA |
| `RISK-001` | `05_risk_checklist.md` | `DRAFT` | Trả lời Procurement/IT và ghi control gap |
| `PILOT-001` | `05_pilot_report_template.md` | `PLANNED_EVIDENCE` | Báo cáo paid pilot với số đo thật |

## 4. Measurement gate

Trước khi One-Pager được dùng như sales material bên ngoài, tối thiểu phải có:

- completion đo được trên replay/pilot và so với ngưỡng 86,3%;
- dataset manifest, ngày chạy và số completed/attempted jobs;
- evidence Directive không được tự gửi khi thiếu approval;
- provider configuration snapshot và data-flow review;
- Pilot Report ghi rõ khoảng đo, mẫu số, incident và limitations.

Cho đến lúc đó, bản One-Pager nộp Lab phải giữ nhãn `ESTIMATE`, `TARGET` và
`DRAFT` đúng chỗ. Đây là tính trung thực của evidence, không phải thiếu sót
trình bày.
