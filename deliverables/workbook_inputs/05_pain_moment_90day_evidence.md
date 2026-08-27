# Phần 5 — Pain Moment, điểm nhúng, 90-Day Plan và Evidence Pack

## 1. Quyết định tóm tắt

| Hạng mục | Quyết định |
|---|---|
| ICP 90 ngày | Khu đô thị có BQL tập trung tại Hà Nội, 5–20 tuyến ra/vào cần theo dõi |
| Pain Moment chính | 06:00 trước cao điểm sáng; BQL đối chiếu mưa/rủi ro tuyến để quyết định cảnh báo; đang ở Telegram vận hành và màn hình hàng đợi BQL |
| Điểm nhúng | Telegram alert/action card → deep link vào approval queue của AURA dashboard |
| Kênh | Founder-led paid pilot, đúng quyết định Phần 4 |
| Month 1 | 30 named accounts, 15 contacted, 5 interviews, ≥4 qualified discoveries, chạy AURA eval |
| Month 2–3 | 8 qualified opportunities, 4 proposals, 2 paid pilots, CAC ≤$800, GM ≥60% |
| Evidence Pack | Eval Results `PLANNED`; Risk Checklist `DRAFT`; Pilot Report `PLANNED` — đều có owner/deadline |

## 2. Pain Moment đủ ba phần

### Câu đã chốt cho controlled-pilot hypothesis

> **06:00 trước cao điểm sáng**, nhân viên BQL đang đối chiếu dự báo mưa, phản
> ánh thực địa và trạng thái các tuyến để quyết định có phát cảnh báo cho cư dân
> hay không; lúc đó họ đang ở **Telegram vận hành và màn hình hàng đợi phê duyệt
> của BQL**.

| Thành phần | Nội dung |
|---|---|
| Mấy giờ? | 06:00, trước cao điểm cư dân rời khu |
| Đang làm gì? | Đối chiếu rủi ro tuyến và quyết định cảnh báo/ứng phó |
| Dùng app nào? | Telegram vận hành; approval queue trên AURA dashboard khi cần duyệt Directive |
| Trigger | Forecast/rain/field signal làm một tuyến vượt threshold hoặc dữ liệu không đủ chắc chắn |
| Giá trị cần giao | Tóm tắt tuyến bị ảnh hưởng, evidence, tier, hành động và nút duyệt/từ chối trong ≤10 phút |

Pain Moment này là `PAIN_HYPOTHESIS`, không phải phát hiện phỏng vấn đã đo. Nó
đủ cụ thể để thiết kế pilot; Month 1 bắt buộc xác nhận với 5 BQL và cần ít nhất
4/5 mô tả cùng pattern. Nếu evidence cho thấy giờ hoặc app khác, phải sửa điểm
nhúng, không ép khách theo giao diện đã build.

### Moment không được dùng

> “Khi khách cần theo dõi mưa/ngập.”

Câu này bị loại vì không xác định thời gian, hành động, trigger hoặc app; không
thể suy ra distribution surface.

## 3. Điểm nhúng cụ thể

```text
Weather/route trigger
        ↓
Telegram alert/action card trong kênh BQL đang trực
        ↓
Advisory: đọc/xác nhận ngay trong luồng
Directive: deep link vào đúng item trong approval queue
        ↓
BQL approve / edit / reject; audit log ghi quyết định
```

### Quyết định UX/distribution

- Không bắt BQL mở homepage AURA rồi tự tìm event.
- Telegram message phải mang route, timestamp, confidence band, evidence và
  action rõ; không chỉ gửi link chung.
- Deep link mở đúng approval item, không mở dashboard mặc định.
- Directive không phát cho cư dân nếu chưa được duyệt; timeout hạ cấp theo
  policy và ghi audit.
- Webhook là bề mặt thay thế cho khách đã có operations system; không tự nhận
  đó là partner channel.
- Resident output có thể tiếp tục qua Telegram; acquisition buyer vẫn là BQL.

### Integration acceptance test

| Test | Gate |
|---|---:|
| Trigger → Telegram delivered | ≥99% `TARGET` trong pilot |
| Action card → đúng approval item | 100% tested Directive scenarios |
| Median time mở approval item | Đo thực tế; không bịa target trước interview |
| Directive bypass approval | 0 |
| Audit trail đủ input/output/user/timestamp | 100% Directive scenarios |

## 4. Kế hoạch 90 ngày

Ngày bắt đầu: **27/08/2026**. Owner duy nhất được ghi là **Dương Tiến Dũng**
vì repository chưa có evidence về thành viên khác; không gán trách nhiệm cho
người không tồn tại.

### Tháng 1 — Learn, 27/08–26/09/2026

Mục tiêu là hiểu buyer/workflow và thay estimate bằng measurement, không scale.

| Workstream | Việc làm | KPI/target | Deadline |
|---|---|---:|---|
| ICP | Lập danh sách khu đô thị có BQL tập trung, 5–20 tuyến | 30 named accounts | 03/09 |
| Access | Founder outreach có log | 15 contacted accounts | 10/09 |
| Pain discovery | Phỏng vấn giờ, việc, app, current cost, buyer | 5 BQL interviews | 26/09 |
| Pain validation | Một pattern được lặp lại | ≥4/5 interviews | 26/09 |
| Qualification | Có pain, buyer, budget path và pilot interest | ≥4 qualified discoveries | 26/09 |
| Eval | Replay + failure + guardrail + Directive test | ≥300 cases | 26/09 |
| Economics | Đo completion theo completed jobs | ≥86,3% hard floor; ≥90% target | 26/09 |

Data phải thu trong mỗi cuộc phỏng vấn:

1. BQL bắt đầu ca kiểm tra lúc nào và peak nào đau nhất?
2. Họ đang mở Telegram, Zalo, dashboard, điện thoại hay sheet nào?
3. Ai được quyền quyết định phát cảnh báo?
4. Quy trình hiện tốn bao nhiêu giờ/ngày và loaded labor cost?
5. Mức $282/$350/$490 tạo phản ứng gì và từ budget line nào?
6. Điều kiện nào làm họ chấp nhận paid pilot?

### Tháng 2 — Prove, 27/09–26/10/2026

| Workstream | Việc làm | KPI/target | Deadline |
|---|---|---:|---|
| Pipeline | Mở rộng từ discovery đã qualify | 8 qualified opportunities lũy kế | 26/10 |
| Proposal | Gửi paid-pilot scope có measurement plan | 4 proposals | 26/10 |
| Pilot | Khởi chạy pilot 30 ngày | ≥1 live paid pilot | 26/10 |
| Procurement | Hoàn thiện risk/data/incident/exit controls | 1 reviewable checklist | 11/10 |
| Instrumentation | Log attempts, completion, delivery, retry, labor, token | 100% pilot jobs có correlation ID | Trước go-live |

Paid pilot không được miễn phí để “lấy logo”. Offer giữ $350/site/tháng, một
site và tối đa 5 tuyến; mọi discount phải ghi lý do và dùng realized revenue
để tính GM.

### Tháng 3 — Validate, 27/10–25/11/2026

| Workstream | Việc làm | KPI/target | Deadline |
|---|---|---:|---|
| Revenue | Chốt controlled paid pilots | 2 customers lũy kế | 25/11 |
| Channel | Ghi founder hours + cash spend | CAC ≤$800/customer | 25/11 |
| Reliability | Đo completed/attempted | Completion ≥90%; không dưới 86,3% | 25/11 |
| Unit economics | Recompute từ provider bill/labor | Direct GM ≥60% | 25/11 |
| Evidence | Xuất Pilot Report có incident/limitation | ≥1 report hoàn chỉnh | 25/11 |
| Trust | Thu written continuation intent/reference | ≥1 văn bản | 25/11 |

### Tháng 4+ — Expand chỉ sau gate

Không mở thêm ngành. Ưu tiên land-and-expand sang tuyến thứ 6+ hoặc site thứ
hai của cùng đơn vị quản lý. Gate bắt buộc:

- 2 paid pilots;
- completion ≥90%;
- direct GM ≥60%;
- không có critical risk breach chưa xử lý;
- ít nhất 1 written continuation intent;
- Risk Checklist đủ để vào Procurement review.

Thiếu bất kỳ gate nào → giữ ngách, sửa reliability/pricing/workflow; không gọi
đó là scale.

## 5. Funnel consistency với Phần 4

```text
30 named accounts
 → 15 contacted
 → 8 qualified opportunities
 → 4 paid-pilot proposals
 → 2 paid pilots
```

Opportunity-to-win = 2/8 = 25%, khớp Channel model. Founder labor 80 giờ +
cash cap $880 = $1.600; nếu thắng 2 khách thì target CAC $800. Đây là target,
không phải actual result.

## 6. Evidence Pack

### 6.1 Eval Results

| Trường | Nội dung |
|---|---|
| Evidence ID | `EVAL-PLAN-001` |
| Hiện có | Định nghĩa job, pricing threshold và eval plan |
| Chưa có | Kết quả AURA đo đủ dataset/run manifest |
| Minimum output | ≥300 cases; completion; delivery; approval bypass; lead time; limitations |
| Owner/deadline | Dương Tiến Dũng · 26/09/2026 |
| Trạng thái | `PLANNED_EVIDENCE` |

Chi tiết:
[`../evidence/05_eval_plan.md`](../evidence/05_eval_plan.md).

### 6.2 Risk Checklist

| Trường | Nội dung |
|---|---|
| Evidence ID | `RISK-001` |
| Hiện có | Alert/HITL design và bản checklist Procurement |
| Chưa có | Config snapshot, data-flow, access evidence, incident tabletop, export/delete test |
| Minimum output | Trả lời hallucination, vendor data, retention, access, incident và exit |
| Owner/deadline | Dương Tiến Dũng · 11/10/2026 |
| Trạng thái | `DRAFT` |

OpenAI API policy hiện hành nói API data không dùng để train trừ khi opt in,
nhưng abuse-monitoring retention mặc định có thể tới 30 ngày; vì vậy AURA phải
chứng minh cấu hình project và data minimization, không chỉ dẫn policy.

Chi tiết:
[`../evidence/05_risk_checklist.md`](../evidence/05_risk_checklist.md).

### 6.3 Pilot Report

| Trường | Nội dung |
|---|---|
| Evidence ID | `PILOT-001` |
| Hiện có | Template và measurement schema |
| Chưa có | Paid-customer result và customer confirmation |
| Minimum output | 30 ngày; attempted/completed; lead time; labor; incident; COGS/GM; limitation |
| Owner/deadline | Dương Tiến Dũng · 25/11/2026 |
| Trạng thái | `PLANNED_EVIDENCE` |

Chi tiết:
[`../evidence/05_pilot_report_template.md`](../evidence/05_pilot_report_template.md).

Không có ô trống vô lý: tài sản chưa tồn tại đều có owner, deadline, minimum
content và quy tắc không được claim sớm.

## 7. Mapping vào tab `5_90Day_Plan`

Dữ liệu chi tiết:

- [`../model_data/05_90_day_plan.csv`](../model_data/05_90_day_plan.csv)
- [`../model_data/05_evidence_pack.csv`](../model_data/05_evidence_pack.csv)

| Khu vực tab | Nội dung |
|---|---|
| Pain Moment | Dùng câu ở §2, gắn `HYPOTHESIS` |
| Integration surface | Telegram action card + deep link approval queue |
| Month 1 | 30 accounts, 15 contacts, 5 interviews, ≥4 discovery, ≥300 eval cases |
| Month 2 | 8 opportunities, 4 proposals, 1 live paid pilot, Risk Checklist |
| Month 3 | 2 paid pilots, CAC ≤$800, completion ≥90%, GM ≥60%, 1 Pilot Report |
| Month 4+ | Land-and-expand trong cùng operator sau đủ gate |
| Evidence Pack | Ba asset, status, owner và deadline tại §6 |

## 8. Checkpoint Phần 5

- [x] Pain Moment có giờ + việc + app.
- [x] Tách hypothesis khỏi interview evidence.
- [x] Điểm nhúng là bề mặt cụ thể, không phải website chung.
- [x] Month 1 là học và measurement, không scale.
- [x] Plan có số, ngày và owner cho từng output.
- [x] Funnel, CAC và số paid pilots khớp Phần 4.
- [x] Expansion có gate và giữ cùng ngách trước khi sang ngành mới.
- [x] Evidence Pack đủ ba tài sản.
- [x] Tài sản chưa có đều có minimum content, owner và deadline.
- [x] Risk answer phân biệt vendor policy với cấu hình AURA phải chứng minh.
- [ ] Pain Moment cần xác nhận ≥4/5 interviews trước khi coi là validated.
- [ ] Eval/Pilot metrics chưa được trình bày như kết quả đã đạt.

## 9. Decision Note dùng trong One-Pager

> AURA tập trung vào Pain Moment 06:00 trước cao điểm sáng, khi BQL đang đối
> chiếu rủi ro tuyến trong Telegram vận hành và cần quyết định cảnh báo; sản
> phẩm nhúng bằng Telegram action card dẫn thẳng tới approval queue, không bắt
> người dùng tìm event trên một website mới. Trong 90 ngày, Dương Tiến Dũng
> chịu trách nhiệm tạo 30 named accounts, 8 qualified opportunities, 4 paid
> proposals và 2 paid pilots với target CAC ≤$800, đồng thời thay completion
> estimate bằng Eval Results. Evidence Pack hiện trung thực ở trạng thái
> planned/draft: Eval Results đến 26/09, Risk Checklist đến 11/10 và Pilot
> Report đến 25/11/2026.
