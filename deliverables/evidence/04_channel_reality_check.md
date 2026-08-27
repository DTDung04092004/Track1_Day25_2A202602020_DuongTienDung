# Phản biện kênh — Channel Reality Check

**Ngày chạy:** 27/08/2026

**Prompt:** Lab §4.7.3 — Channel Reality Check

## 1. Prompt input — English

```text
I am choosing ONE go-to-market channel for the next 90 days.

My numbers:
- ARPU: USD 350 per month; Gross margin: 73.1558%
- Segment: mid-market buying motion, low-ACV entry package
- CAC budget: USD 4,608.82 per customer
- Chosen channel: Sales-Led, specifically a founder-led paid pilot motion
- Pain moment: working hypothesis only — around 06:00 or 16:30,
  the property-management team checks route and weather risk in the
  AURA dashboard and Telegram before resident commute peaks

Challenge AE velocity, CAC affordability, pain-moment specificity,
partner assumptions, and the strongest argument against this channel.
Do not treat estimates as actual results.
```

## 2. AE velocity

```text
Annualized ACV = $350 × 12 = $4.200
Reference quota = $500.000/year
Deals/year = $500.000 / $4.200 = 119,05
Deals/working day = 119,05 / 240 = 0,496
```

Phản biện: velocity thấp hơn một deal/ngày nên không bất khả thi về số lượng,
nhưng đây chưa phải bằng chứng rằng AURA nuôi nổi một AE. Quota là historical
heuristic; cash efficiency phải kiểm riêng.

Quyết định: `ACCEPT`. Giữ phép tính trong workbook nhưng thêm dòng **“không
tuyển AE trong 90 ngày”** để tránh diễn giải sai.

## 3. CAC affordability

```text
Monthly gross profit = $350 × 73,1558% = $256,045368
CAC budget = $256,045368 × 18 = $4.608,82

Rep-driven CAC = $8.000 / 25% = $32.000
Gap = $32.000 / $4.608,82 = 6,94×
```

Ngay cả sensitivity dùng POC conversion 50%, CAC còn $16.000, tương đương
3,47× ngân sách. Chỉ riêng cost/opportunity $8.000 đã bằng 1,74× toàn bộ CAC
budget trước khi tính deal thua.

Quyết định: `ACCEPT`. Loại motion SDR/AE có trả lương khỏi 90 ngày đầu. Không
được lấy việc ACV >$3.000 để kết luận Sales-Led có thể scale.

## 4. Founder-led exception cần được chứng minh

Founder-led sales chỉ hợp lệ nếu chạy như thí nghiệm có trần:

| Biến | Gate 90 ngày |
|---|---:|
| Qualified opportunities | 8 |
| Paid pilot wins | 2 |
| Opportunity-to-win | 25% |
| Acquisition hours | 80 giờ |
| Cash spend | ≤$880 |
| Total acquisition cost | ≤$1.600 |
| Target CAC | ≤$800/customer |
| Target payback | ≤3,13 tháng |

Phản biện mạnh nhất: founder-led motion có thể tạo ra hai design partners nhưng
không chứng minh khả năng scale; founder time thường bị định giá thấp hoặc bỏ
quên. Quyết định: `ACCEPT`. Log toàn bộ giờ founder ở rate $9/giờ, không gọi
$800 là actual CAC trước khi có hai paid wins.

## 5. Pain Moment stress test

Giả thuyết “khi mưa lớn” bị `REJECT` vì không cho biết giờ, việc và app. Câu
working hypothesis 06:00/16:30 + kiểm tra tuyến + dashboard/Telegram đã đủ để
định danh integration surface, nhưng thời điểm chưa có interview evidence.

Quyết định: `PARTIAL`. Chuyển sang Phần 5 với nhãn `HYPOTHESIS`; bắt buộc hỏi
BQL về giờ trực, màn hình/kênh đang mở và trigger hành động trước khi chốt Pain
Moment.

## 6. Partner reality check

Không có tên partner đã liên hệ hoặc bằng chứng quan hệ trong repository.
Vì vậy Partner-Led bị loại khỏi quyết định hiện tại; không chạy bài toán
incentive trên một partner giả định.

Quyết định: `ACCEPT`. Có thể nghiên cứu partner sau khi direct pilot chứng minh
job, GM và Evidence Pack, nhưng không tính đó là kênh của 90 ngày này.

## 7. Kết quả accept/reject

- `ACCEPT`: Sales-Led chỉ ở dạng founder-led paid pilot, không phải hired AE.
- `ACCEPT`: dùng $32.000 rep-driven CAC để chứng minh motion có AE không đủ khả
  năng chi trả.
- `ACCEPT`: giữ cả kịch bản mid-market 18 tháng và SMB 12 tháng.
- `ACCEPT`: cap CAC founder-led $800, log cả thời gian và tiền mặt.
- `PARTIAL`: Pain Moment là working hypothesis đến khi Phần 5 xác minh.
- `REJECT`: gọi founder-led target là “actual CAC”.
- `REJECT`: chọn Partner-Led khi chưa có tên và trạng thái liên hệ.

## 8. Fast falsification

Kênh bị coi là không có access nếu sau **30 named target accounts** và outreach
có theo dõi, AURA không tạo được ít nhất **4 qualified discovery meetings**.
Motion bị coi là không affordable nếu forecast CAC vượt $4.608,82 hoặc payback
vượt 18 tháng. Khi đó không mở kênh thứ hai âm thầm; phải quay lại pricing,
ICP hoặc integration surface và ghi decision change.
