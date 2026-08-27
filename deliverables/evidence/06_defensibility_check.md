# Monetization One-Pager Defensibility Check

**Ngày chạy:** 27/08/2026

**Prompt:** Lab §4.7.5 — One-Pager Defensibility Check

**Reviewer mode:** Series A investor / skeptical CFO

## 1. Number provenance audit

| Number/claim | Why this number? | Kết luận |
|---|---|---|
| $0,00673 Cost/Job | $93,954632 Direct COGS / 13.968 completed jobs | `PASS_ARITHMETIC`; completion vẫn estimate |
| $281,86 floor | 3 × $93,954632 monthly Direct COGS | `PASS` |
| $350 price | Giao vùng hai labor anchors $350–$378; controlled-pilot hypothesis | `PARTIAL`; WTP chưa đo |
| 73,2% GM | ($350 − $93,954632) / $350 | `PASS_ARITHMETIC` |
| 86,3% breakeven | Giải sensitivity equation ở target GM 60% | `PASS_ARITHMETIC` |
| $4.608,82 CAC budget | $350 × 73,1558% × 18 tháng | `PASS_ARITHMETIC`; retention chưa đo |
| 0,496 deal/day | $500.000 / $4.200 / 240 | `PASS_HEURISTIC`; không phải hiring approval |
| $32.000 rep CAC | $8.000/opportunity / 25% win | `BENCHMARK`, không phải actual AURA |
| $800 founder CAC | $1.600 cap / 2 target wins | `TARGET`, không phải actual AURA |
| 30→15→8→4→2 funnel | Capacity-limited 90-day learning plan | `TARGET` |

Không còn số nào được viết như measured result nếu chưa có dataset/bill/cohort.

## 2. Claim bị push back đầu tiên

**“Completion 97%.”** Đây là input ảnh hưởng Cost/Job, GM và breakeven buffer,
nhưng chưa có AURA run manifest. Reviewer sẽ hỏi attempted/completed count,
event slices và failure injection.

Quyết định: `ACCEPT`. Đưa nhãn `ESTIMATE` cạnh mọi lần xuất hiện, hiển thị
breakeven 86,3% và deadline Eval 26/09/2026 ngay trên One-Pager.

## 3. Genericness test

Các câu cụ thể không thể thay tên sản phẩm rồi dùng lại nguyên văn:

- job theo một tuyến/chu kỳ 15 phút;
- BQL, Directive approval và timeout policy;
- 06:00 + Telegram + approval queue;
- 5 tuyến, $350/site, $50/tuyến mở rộng;
- managed MQTT là architecture cost risk;
- funnel 30→15→8→4→2 và evidence deadlines cụ thể.

Kết luận: `PASS`; vẫn cần customer language sau 5 interviews để thay wording do
founder tự mô tả.

## 4. Pricing consistency

```text
Direct COGS                  $93,954632
Completed jobs              13.968
Cost/Job                    $0,00672642
Price                       $350
GM                          73,1558%
Minimum completion for 60%  86,3414%
```

Các công thức khớp. Full-loaded overhead được hiển thị riêng; One-Pager không
gọi pilot một khách là full-loaded profitable.

## 5. Channel logic

Channel theo buyer và economics, không chọn độc lập:

- PLG fail vì site setup + multi-stakeholder + safety review chưa self-serve;
- hired AE fail vì CAC benchmark 6,94× budget;
- Partner-Led fail vì chưa có named contacted partner;
- founder-led paid pilot giữ direct evidence access và cap CAC.

Kết luận: `PASS_WITH_GATE`. Điểm yếu lớn nhất là founder-led access chưa được
chứng minh trên named-account cohort.

## 6. Một edit làm tăng defensibility

Đề xuất: đặt **measurement gate** ngay dưới pricing thay vì để ở Evidence block.

Quyết định: `ACCEPT`. One-Pager final hiển thị câu “không ký như mô hình đã
chứng minh cho đến khi AURA Eval thay completion 97% estimate” ngay sau bảng
Pricing.

## 7. Two-minute reader preflight

Đây là AI-simulated preflight, không được ghi là human reader test.

| Câu người đọc phải trả lời | Câu trả lời tìm thấy trong ≤2 phút |
|---|---|
| Bán gì, cho ai, theo đơn vị gì? | AURA cho BQL; $350/site-month gồm 5 tuyến + $50 active route-month mở rộng |
| Có lãi trên mỗi đơn vị không? | Direct COGS $93,95; GM 73,2%; breakeven completion 86,3% |
| Tiếp cận qua đâu và vì sao? | Founder-led paid pilot vì product chưa self-serve, AE CAC 6,94× budget và chưa có partner thật |

Ba câu hỏi còn hợp lý mà reader có thể hỏi:

1. Completion đo thực tế là bao nhiêu?
2. BQL thật có xác nhận $350 và Pain Moment 06:00 không?
3. Data-flow/export-delete controls đã test chưa?

Cả ba đã có owner/deadline; không có câu nào cần bịa để trả lời. Human reader
test vẫn nên được thực hiện trước khi gửi One-Pager ra ngoài phạm vi chấm Lab.


## 8. Post-audit revision before submission

- `ACCEPT`: One-Pager final now shows both required adjacent-market benchmarks:
  Tomorrow.io Weather API and Everbridge 360, each with packaging, current
  published price status and official URL.
- `ACCEPT`: GPT-4o mini is labeled a **commercial pricing scenario**, not
  measured runtime billing, because P-033 provider selection is configurable.
- Human two-minute reader test remains `NOT_RUN` until a real reader completes
  `06_human_reader_test.md`.
