# AURA — Monetization One-Pager

**AI-powered Urban Weather Risk Awareness Agent**  
**Buyer:** Giám đốc vận hành/Giám đốc BQL khu đô thị  
**Budget:** Vận hành và an toàn cư dân

> AURA giúp BQL phát hiện rủi ro ngập theo tuyến và chuyển dữ liệu thời tiết
> thành cảnh báo cùng kế hoạch ứng phó có kiểm soát trước giờ cư dân di chuyển.
> Mốc lead time 30–60 phút là `PRODUCT_TARGET`, chưa phải kết quả pilot.

## 1. Pricing

| Trường | Quyết định | Workbook trace |
|---|---|---|
| Value Metric | Hybrid: site-month + active route-month vượt 5 tuyến | `3_Value_Metric!B20` |
| Controlled-pilot package | $350/site/tháng; 1 site, tối đa 5 tuyến | `2_Pricing!B9` |
| Expansion hypothesis | $50/tuyến-tháng từ tuyến thứ 6 | `2_Pricing!B10` |
| Job | Một tuyến được giám sát/xử lý hoàn tất trong chu kỳ 15 phút | `1_Cost_Job!B4` |
| Direct Cost/Job | $0,00673 ≈ 175 VND/completed job | `1_Cost_Job!B64` |
| Direct price floor | $281,86/site/tháng = 3× Direct COGS | `2_Pricing!B8` |
| Direct Gross Margin | 73,2% tại completion 97% `ESTIMATE` | `2_Pricing!B12` |
| Breakeven completion | 86,3% để GM ≥60% | `2_Pricing!B20` |
| Price anchor | 50–70% của monitoring labor/operator estimate; phải xác minh buyer | `2_Pricing!B35:B42` |

### Hai benchmark Value Metric

| Sản phẩm | Packaging/Value Metric | Giá công bố ngày 27/08/2026 | Nguồn |
|---|---|---|---|
| Tomorrow.io Weather API | Monitored location / weather alert / API coverage | Free: 1 monitored location + 1 alert; Enterprise: custom | https://www.tomorrow.io/weather-api/ |
| Everbridge 360 | Package theo people, locations, geographic areas và độ phức tạp | Custom pricing | https://www.everbridge.com/platform/critical-event-management/ |

Hai benchmark này là **adjacent market evidence**, không phải kết quả AURA.
Chúng hỗ trợ lập luận rằng sản phẩm gần AURA thường đóng gói theo phạm vi/coverage
thay vì theo “thiệt hại tránh được”.

**Pricing gate:** không ký như mô hình đã chứng minh cho đến khi AURA Eval
thay completion 97% estimate. Managed MQTT hoặc khách chỉ trả $175/tháng làm
mô hình gãy và bắt buộc repackage/reprice.

**LLM pricing note:** workbook dùng `gpt-4o-mini` làm commercial pricing
scenario có giá công khai để stress-test chatbot. Đây không phải claim rằng
runtime hiện tại của P-033 đã được đo/billed bằng OpenAI; trước paid pilot phải
khóa production provider và thay estimate bằng billing/usage log thật.

## 2. GTM

| Trường | Quyết định | Workbook trace |
|---|---|---|
| Kênh 90 ngày | Sales-Led — founder-led paid pilot; không tuyển AE | `4_Channel_Fit!B48` |
| CAC budget | $4.608,82/customer theo GM × 18 tháng | `4_Channel_Fit!B9` |
| AE velocity check | 0,496 deal/ngày tại ACV $4.200 | `4_Channel_Fit!B18` |
| Rep-driven reality | CAC $32.000, cao hơn budget 6,94× | `4_Channel_Fit!B22:B23` |
| Founder-led target | 8 opportunities → 4 proposals → 2 paid pilots; CAC ≤$800 | `4_Channel_Fit!B28:B36` |
| Pain Moment | 06:00; BQL đối chiếu rủi ro tuyến; Telegram + approval queue | `5_90Day_Plan!B4` |
| Điểm nhúng | Telegram action card → deep link đúng Directive approval item | `5_90Day_Plan!B5` |

**90-day gates:** 30 named accounts, 5 BQL interviews, ≥300 eval cases, 2 paid
pilots, completion ≥90%, Direct GM ≥60%, CAC ≤$800 và ≥1 Pilot Report.

## 3. Evidence

| Asset | Trạng thái hiện tại | Owner/deadline | Workbook trace |
|---|---|---|---|
| Eval Results | `PLANNED`: ≥300 cases; completion, delivery, approval bypass, lead time, limitations | Dương Tiến Dũng · 26/09/2026 | `5_90Day_Plan!A28:H28` |
| Risk Checklist | `DRAFT`: data flow, provider config, access, incident, export/delete | Dương Tiến Dũng · 11/10/2026 | `5_90Day_Plan!A29:H29` |
| Pilot Report | `PLANNED`: 30 ngày, results, COGS/GM, incidents, limitations, customer confirmation | Dương Tiến Dũng · 25/11/2026 | `5_90Day_Plan!A30:H30` |

OpenAI API documentation says API data is not used for training unless opted
in, while default abuse-monitoring retention may be up to 30 days. AURA vẫn
phải chứng minh project configuration, minimization và data flow; vendor policy
không thay thế control evidence.

## Decision

**Proceed with a paid controlled pilot, not scale.** Chỉ mở rộng sang tuyến/site
khác trong cùng operator sau khi đạt reliability, GM, CAC và risk gates. Không
bán Outcome cho đến khi Attribution được AURA Eval/Pilot chứng minh.
