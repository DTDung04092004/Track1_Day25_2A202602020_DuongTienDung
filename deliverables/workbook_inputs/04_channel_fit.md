# Phần 4 — Channel Fit và Affordability Test

## 1. Quyết định tóm tắt

| Output bắt buộc | Kết quả |
|---|---:|
| ARPU | $350/customer/tháng |
| Direct Gross Margin | 73,1558% |
| Segment dùng cho payback | Mid-market buying motion |
| Ngân sách CAC | **$4.608,82/customer ≈ 119,83 triệu VND** |
| Annualized ACV | **$4.200/customer/năm ≈ 109,2 triệu VND** |
| Deal/AE/ngày | **0,496** |
| Rep-driven CAC estimate | **$32.000/customer ≈ 832 triệu VND** |
| Gap benchmark | **6,94× cao hơn CAC budget** |
| Kênh duy nhất trong 90 ngày | **Sales-Led — founder-led paid pilot** |
| Partner-Led | Không chọn; chưa có partner cụ thể đã liên hệ |

Kết luận không phải “Sales-Led nói chung là rẻ”. Kết luận là **không nuôi được
motion SDR/AE theo benchmark ở price point hiện tại**, nhưng có thể chạy một
motion founder-led giới hạn để học và lấy evidence, nếu CAC thực tế giữ dưới
$800/customer. Trong 90 ngày không tuyển AE và không chạy PLG/Partner-Led song
song.

## 2. Nguồn và artefact

- Benchmark có ngày kiểm tra:
  [`../evidence/channel_benchmark_snapshot_2026-08-27.md`](../evidence/channel_benchmark_snapshot_2026-08-27.md)
- Dữ liệu nhập `4_Channel_Fit`:
  [`../model_data/04_channel_fit.csv`](../model_data/04_channel_fit.csv)
- Scorecard 6 tiêu chí:
  [`../model_data/04_channel_scorecard.csv`](../model_data/04_channel_scorecard.csv)
- Kết quả Prompt §4.7.3 và accept/reject:
  [`../evidence/04_channel_reality_check.md`](../evidence/04_channel_reality_check.md)

Các nhãn được dùng:

- `DECISION`: lựa chọn thương mại hiện tại.
- `DERIVED`: tính từ input đã ghi.
- `BENCHMARK`: dữ liệu bên ngoài, không phải kết quả AURA.
- `90_DAY_TARGET`: gate cần đạt, chưa phải actual.
- `EVIDENCE_GAP`: chưa có bằng chứng; không được viết như đã làm.

## 3. Phân khúc và payback window

### Chọn mid-market buying motion

AURA có ACV đầu vào thấp, nhưng quy trình mua mang tính mid-market vì:

1. Economic buyer là Giám đốc vận hành/Giám đốc BQL, không phải cá nhân.
2. Ops, IT/Information Security và Procurement cùng tham gia quyết định.
3. Mỗi site cần cấu hình tuyến, nguồn dữ liệu, workflow phê duyệt và pilot.
4. Sản phẩm liên quan cảnh báo an toàn nên không thể self-serve rồi tự đưa vào
   vận hành mà không có review.

Do đó dùng payback ceiling **18 tháng**. Để tránh segment override làm đẹp số,
mô hình chạy thêm SMB ceiling 12 tháng; kết luận chọn kênh không thay đổi.

## 4. Channel Affordability Test

### 4.1 Ngân sách CAC từ chính mô hình AURA

```text
Monthly gross profit = ARPU × GM
                     = $350 × 73,1558%
                     = $256,045368

Mid-market CAC budget = $256,045368 × 18 tháng
                      = $4.608,816624/customer
                      ≈ 119,83 triệu VND

SMB stress budget = $256,045368 × 12 tháng
                  = $3.072,544416/customer
                  ≈ 79,89 triệu VND
```

$4.608,82 là **trần** được phép chi, không phải mục tiêu phải tiêu hết. Dùng
trần này mà chưa có retention evidence cũng chưa đủ chứng minh LTV/CAC.

### 4.2 LTV/CAC gate

Bessemer khuyến nghị `LTV/CAC ≥ 3×`. AURA chưa có cohort renewal nên không bịa
customer lifetime:

```text
Lifetime cần có nếu CAC = $4.608,82
  = 3 × CAC / monthly gross profit
  = 54 tháng

Lifetime cần có nếu founder-led CAC = $800
  = 3 × $800 / $256,045368
  = 9,37 tháng
```

Vì retention chưa đo, trạng thái LTV/CAC là `UNVERIFIED`. Founder-led target
làm ngưỡng 3× dễ đạt hơn đáng kể, nhưng chỉ được đánh dấu pass khi khách trả
tiền và duy trì đủ thời gian.

## 5. Inside Sales velocity test

Dùng historical heuristic của Tunguz để kiểm tra số lượng deal, không dùng làm
salary benchmark cho Việt Nam:

```text
Annualized ACV = $350 × 12 = $4.200
Reference AE quota = $500.000/năm

Deals/AE/năm = $500.000 / $4.200
             = 119,05

Deals/AE/ngày = 119,05 / 240 ngày làm việc
              = 0,496
```

**Velocity ≤1 deal/ngày nên khả thi về số học.** Tuy nhiên ACV chỉ vượt ngưỡng
heuristic $3.000 một khoảng nhỏ; phép tính này không cover cost/opportunity,
sales cycle, security review hay CAC. Vì vậy đây không phải phê duyệt tuyển AE.

## 6. Rep-driven reality check

Với benchmark mid-market $8.000/opportunity và win rate 25% của bài Lab:

```text
Rep-driven CAC = $8.000 / 25%
               = $32.000/customer

Gap = $32.000 / $4.608,82
    = 6,94× CAC budget
```

Chỉ riêng cost/opportunity đã là 1,74× toàn bộ budget. Ngay cả khi dùng
sensitivity POC conversion 50% từ ICONIQ:

```text
CAC = $8.000 / 50% = $16.000
Gap = $16.000 / $4.608,82 = 3,47×
```

Kết luận: **hired rep/SDR motion không affordable ở $350/tháng**. Đây là lý do
loại việc “tuyển sales” khỏi 90 ngày, dù deal/day trông khả thi.

## 7. Đánh giá ba kênh

### 7.1 PLG

Điểm mạnh là CAC lý thuyết thấp, nhưng AURA chưa đủ điều kiện:

- chưa có self-serve site setup và data-source validation;
- chưa có onboarding không cần người;
- quyết định cảnh báo cần BQL, IT và Procurement;
- sản phẩm an toàn không tự giải thích chỉ bằng signup/demo.

PLG có thể là lớp dùng thử sau này, không phải acquisition channel của 90 ngày.

### 7.2 Sales-Led

Phù hợp nhất với discovery và controlled pilot. Tuy nhiên phải tách hai motion:

| Motion | Kết luận |
|---|---|
| SDR/AE team | `REJECT`: benchmark CAC cao hơn budget 6,94× |
| Founder-led paid pilot | `SELECT`: có thể cap cost, học trực tiếp và lấy Pilot Report |

### 7.3 Partner-Led

Repository không có tên partner đã liên hệ, incentive, commercial terms hoặc
trạng thái trao đổi. “Tích hợp với nền tảng quản lý khu đô thị” chỉ là ý tưởng,
không phải kênh. Partner-Led vì vậy không được chọn hoặc chấm như kênh sẵn có.

## 8. Scorecard sáu tiêu chí

Thang điểm 1 = không phù hợp/chưa có bằng chứng; 5 = phù hợp và kiểm chứng được
trong 90 ngày. Trọng số bằng nhau để tránh điều chỉnh trọng số theo kết quả.

| Tiêu chí | PLG | Sales-Led | Partner-Led |
|---|---:|---:|---:|
| Buyer access hiện có | 1 | 3 | 1 |
| Fit với multi-stakeholder/safety purchase | 1 | 5 | 4 |
| Affordability cho exact motion | 5 | 4 | 4 |
| Tốc độ tạo decision-quality evidence | 2 | 5 | 2 |
| Product readiness | 1 | 4 | 2 |
| Kiểm soát quan hệ khách và pilot evidence | 2 | 5 | 2 |
| **Tổng** | **12** | **26** | **15** |

Sales-Led thắng scorecard chỉ khi được hiểu là founder-led paid pilot. Nếu thay
bằng hired AE, điểm affordability phải giảm và quyết định phải chạy lại.

## 9. Motion đã chốt — Founder-led paid pilot

### Funnel và cost cap 90 ngày

| Biến | Target |
|---|---:|
| Named target accounts | 30 |
| Qualified opportunities | 8 |
| Paid pilot proposals | 4 |
| Paid pilot wins | 2 |
| Opportunity-to-win | 25% |
| Founder acquisition hours | 80 giờ |
| Cash expense cap | $880 |
| Total acquisition cost cap | $1.600 |
| Target CAC | **≤$800/customer ≈ 20,8 triệu VND** |
| Target CAC payback | **≤3,13 tháng** |

Phân bổ cash cap:

- $480 cho site visit/di chuyển: tối đa $60 × 8 opportunity;
- $200 cho demo/data/outreach tools;
- $200 cho proposal, security và legal collateral.

Founder labor không miễn phí: 8 opportunity × 10 giờ × $9/giờ = $720. Tổng
$720 labor + $880 cash = $1.600. Actual CAC chỉ được tính sau khi có số deal
won thật.

### Entry offer

- Paid controlled pilot $350/site/tháng, ưu tiên kỳ 3 tháng.
- Một site, tối đa 5 tuyến, basic SLA/support theo scope Phần 3.
- Pilot phải có measurement plan và quyền dùng dữ liệu đã ẩn danh cho Pilot
  Report; không giảm xuống free pilot chỉ để tăng conversion.
- Không hứa enterprise HA/SLA hoặc Outcome pricing.

### Stop và scale gates

1. **Access gate:** sau outreach tới 30 named accounts mà có dưới 4 qualified
   discovery meetings → ICP/access assumption fail.
2. **Economics gate:** forecast CAC >$4.608,82 hoặc payback >18 tháng → motion
   fail; quay lại ICP/pricing, không thêm kênh thứ hai.
3. **90-day target gate:** dưới 2 paid pilots hoặc CAC >$800 → không tuyên bố
   channel repeatable.
4. **Hiring gate:** chưa tuyển AE cho đến khi ít nhất 5 paid pilots liên tiếp có
   CAC ≤$1.000, win rate ≥25% và sales process lặp lại được.

## 10. Pain Moment handoff sang Phần 5

Working hypothesis để chạy Channel Reality Check:

> Khoảng 06:00 hoặc 16:30 trước giờ cư dân di chuyển, BQL đang kiểm tra rủi ro
> tuyến trên dashboard và Telegram để quyết định có phát cảnh báo hay không.

Đây là `HYPOTHESIS`, chưa phải Pain Moment đã chốt. Phần 5 phải phỏng vấn để
xác minh đúng giờ, việc đang làm và app đang mở. Nếu BQL thực tế dùng Zalo,
điện thoại hoặc dashboard khác, integration surface phải đổi theo evidence.

## 11. Mapping vào tab `4_Channel_Fit`

| Trường | Giá trị |
|---|---:|
| ARPU/month | $350 |
| Gross Margin | 73,1558% |
| Segment | Mid-market |
| Payback months | 18 |
| CAC budget | $4.608,816624 |
| ACV | $4.200 |
| AE quota | $500.000 historical heuristic |
| Deals/AE/year | 119,0476 |
| Deals/AE/day | 0,4960 |
| Cost/opportunity | $8.000 benchmark |
| Win rate | 25% assumption |
| Rep-driven CAC | $32.000 |
| Gap | 6,9432× |
| Selected channel | Sales-Led — founder-led paid pilot |
| Partner | N/A; not selected; no contacted partner |

## 12. Checkpoint Phần 4

- [x] Dùng ARPU và GM từ chính Part 3, không lấy CAC của công ty khác làm budget.
- [x] Tính CAC budget bằng gross-margin-adjusted revenue.
- [x] Segment và payback window có lý do; có SMB stress case.
- [x] Tính ACV, deal/AE/năm và deal/AE/ngày.
- [x] Đối chiếu cost/opportunity và win rate; ghi gap multiple.
- [x] Không đánh đồng “deal/day khả thi” với “CAC affordable”.
- [x] Chấm đủ ba kênh và chốt đúng một kênh.
- [x] Partner-Led không được chọn khi chưa có partner thật.
- [x] Founder-led hours được tính vào CAC, không coi founder là miễn phí.
- [x] Có cost cap, funnel target và falsification gate.
- [x] Đã chạy Prompt §4.7.3 và ghi accept/reject/partial.
- [ ] Actual CAC, win rate và sales cycle chưa có; owner: Dương Tiến Dũng,
  deadline: kết thúc 90-day paid-pilot cohort.
- [ ] LTV/CAC chưa được phép đánh dấu pass đến khi có retention/renewal evidence.

## 13. Decision Note dùng trong One-Pager

> AURA chọn **Sales-Led dưới dạng founder-led paid pilot** làm kênh duy nhất
> trong 90 ngày. Với ARPU $350, GM 73,2% và buying motion mid-market, CAC budget
> là $4.608,82; ACV $4.200 yêu cầu 0,496 deal/AE/ngày nên velocity khả thi, nhưng
> rep-driven CAC $32.000 cao hơn budget 6,94× nên không tuyển AE. Motion founder
> đặt mục tiêu 8 qualified opportunities, 2 paid pilots và CAC ≤$800; PLG bị
> loại vì chưa self-serve, còn Partner-Led bị loại vì chưa có partner cụ thể đã
> liên hệ.
