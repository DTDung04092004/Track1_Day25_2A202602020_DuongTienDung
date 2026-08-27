# Phần 3 — Cost/Job, vùng giá và breakeven containment

## 1. Quyết định tóm tắt

Mô hình này định giá **controlled pilot** của AURA cho một khu đô thị, tối đa
5 tuyến giám sát. Mọi con số chưa được chứng minh bằng log hoặc hóa đơn đều có
nhãn `ESTIMATE`; không dùng số Eval của sản phẩm khác làm bằng chứng cho AURA.

| Output bắt buộc | Kết quả base case |
|---|---:|
| Attempted jobs/tháng | 14.400 |
| Completion/containment | **97% `ESTIMATE` — chưa đo** |
| Completed jobs/tháng | 13.968 |
| Direct Cost/Job | **$0,00673 ≈ 175 VND/job hoàn thành** |
| Giá sàn trực tiếp, `3 × Cost/Job` | **$0,02018/job; tương đương $282/site/tháng ≈ 7,33 triệu VND** |
| Giá bán controlled pilot đề xuất | **$350/site/tháng ≈ 9,10 triệu VND** |
| Giá bán quy đổi theo completed job | **$0,0251/job ≈ 651 VND/job** |
| Direct Gross Margin | **73,2%** |
| Breakeven completion để GM ≥ 60% | **86,3%** |
| So với trạng thái hiện tại | 97% `ESTIMATE`, cao hơn ngưỡng 10,7 điểm %; **chưa được xác nhận** |

Khách không bị xuất hóa đơn theo từng chu kỳ 15 phút. Cost/Job là đơn vị kiểm
soát kinh tế nội bộ; đơn vị thương mại vẫn là Hybrid đã chốt ở Phần 2:

```text
Hóa đơn tháng = phí nền cho 1 khu đô thị-tháng
              + phí cho tuyến active vượt 5 tuyến bao gồm
```

## 2. Phạm vi, nguồn và trạng thái bằng chứng

### Thứ tự ưu tiên nguồn

1. `CODE`/`PRODUCT_SCOPE`: code và tài liệu AURA quyết định model, scheduler,
   kênh và phạm vi MVP.
2. `PUBLISHED_PRICE`: trang giá chính thức, có ngày kiểm tra 27/08/2026.
3. `ESTIMATE`: giả định kế hoạch bắt buộc thay bằng log, hóa đơn hoặc phỏng vấn.
4. `DERIVED`: số tính trực tiếp từ ba nhóm trên.

Snapshot giá và lý do cho các khoản $0 nằm tại
[`../evidence/cost_pricing_snapshot_2026-08-27.md`](../evidence/cost_pricing_snapshot_2026-08-27.md).
Dữ liệu dạng bảng để nhập workbook nằm tại
[`../model_data/03_cost_model.csv`](../model_data/03_cost_model.csv) và bảng
sensitivity tại
[`../model_data/03_sensitivity.csv`](../model_data/03_sensitivity.csv).
Kết quả chạy prompt phản biện §4.7.1 cùng quyết định accept/reject nằm tại
[`../evidence/03_cfo_stress_test.md`](../evidence/03_cfo_stress_test.md).

### Phạm vi base case

| Biến | Giá trị | Trạng thái | Căn cứ |
|---|---:|---|---|
| Số tuyến | 5 | `PRODUCT_SCOPE` | AURA MVP triển khai 5–8 tuyến; package cơ sở chốt 5 tuyến |
| Chu kỳ | 15 phút | `CODE` | `SCHEDULER_INTERVAL_SEC = 900` |
| Chu kỳ/ngày | 96 | `DERIVED` | 24 × 60 ÷ 15 |
| Ngày/tháng | 30 | `MODEL_ASSUMPTION` | Tháng chuẩn hóa để so sánh |
| Attempted jobs | 14.400 | `DERIVED` | 5 × 96 × 30 |
| Completion rate | 97% | `ESTIMATE` | Giả định kế hoạch; AURA chưa có replay/pilot log hoàn chỉnh |
| Completed jobs | 13.968 | `DERIVED` | 14.400 × 97% |

Mẫu số của Cost/Job là **13.968 completed jobs**, không phải 14.400 attempted
jobs. Nếu chia nhầm cho attempted jobs, Cost/Job sẽ bị ghi thấp hơn khoảng
3,1% trong base case.

## 3. Token math audit

P-033 có settings mặc định `gpt-4o-mini`, nhưng `chat_agent` hỗ trợ nhiều
provider và chọn provider khả dụng theo thứ tự cấu hình. Vì Lab cần một price
scenario có nguồn công khai và audit được, base case Day25 dùng **giá
`gpt-4o-mini` như commercial pricing assumption cho chatbot cư dân**, không gọi
đó là runtime billing đã đo. Trước paid pilot phải khóa production provider và
thay giả định này bằng billing/usage log thật. Base path chấm rủi ro và tạo cảnh
báo dùng logic xác định, vì vậy không áp LLM cost cho toàn bộ 14.400 chu kỳ.

### Giả định usage

| Input | Giá trị | Trạng thái |
|---|---:|---|
| Câu hỏi cư dân | 600/tháng | `ESTIMATE`: 20/ngày × 30 |
| Tỷ lệ cần gọi LLM | 70% | `ESTIMATE` |
| LLM calls | 420/tháng | `DERIVED` |
| Cached input | 2.000 token/call | `ESTIMATE`; phải kiểm bằng `cached_tokens` |
| Fresh input | 3.000 token/call | `ESTIMATE` |
| Output | 450 token/call | `ESTIMATE` |

Giá công khai kiểm tra ngày 27/08/2026: input $0,15/1M, cached input
$0,075/1M và output $0,60/1M token.

```text
Cached input = 2.000 × $0,075 / 1M = $0,00015
Fresh input  = 3.000 × $0,15  / 1M = $0,00045
Output       =   450 × $0,60  / 1M = $0,00027
LLM/call                                $0,00087
LLM/tháng    = 420 × $0,00087        = $0,36540
```

Không cache, chi phí sẽ là $0,42840/tháng. Cache tiết kiệm $0,063/tháng,
tương đương **14,7%**, không dùng con số 38% của worked example vì prompt AURA
có telemetry và lịch sử thay đổi theo truy vấn. Batch có thể dùng cho
eval/backtest ngoại tuyến; không đưa vào base case vì chat và cảnh báo cần đáp
ứng gần thời gian thực.

## 4. Cost stack đủ năm thành phần

### 4.1 Direct COGS

| Thành phần | Chi phí/tháng | Trạng thái và công thức |
|---|---:|---|
| API — GPT-4o mini | $0,365400 | `DERIVED`: 420 calls × $0,00087 |
| Retry LLM 8% | $0,029232 | `ESTIMATE/DERIVED`: $0,3654 × 8% |
| Open-Meteo Commercial Standard | $29,000000 | `VERIFY_AT_CHECKOUT`; không dùng Free API cho thương mại |
| Render web + Postgres | $13,000000 | Snapshot chính thức 07/2026 |
| Pilot self-host Mosquitto | $3,000000 | `ESTIMATE`; chưa có HA/SLA |
| Logging và backup reserve | $5,000000 | `ESTIMATE` |
| Internal LLM QA | $12,600000 | 420 × 10% × 2 phút ÷ 60 × $9/giờ |
| Triage ngoại lệ | $12,960000 | 432 incomplete × 10% sample × 2 phút ÷ 60 × $9/giờ |
| Direct support | $18,000000 | 2 giờ × $9/giờ |
| **Tổng Direct COGS** | **$93,954632** | Không gồm R&D/sales overhead |

### 4.2 Các khoản $0 có lý do

- Speech STT/TTS: $0 vì MVP chỉ có text qua web/Telegram.
- Telegram Bot API: $0 trong scope hiện tại; không gồm SMS/voice.
- Vector DB: $0 vì Technical Design dùng direct knowledge/tool calling.
- LLM alert generation: $0 vì base path dùng deterministic generation;
  chatbot LLM đã được tính riêng.
- Thời gian BQL phê duyệt Directive: $0 COGS theo HITL biến thể A; khách chịu
  lao động phê duyệt, không phải AURA.

Khoản $0 không có nghĩa là “miễn phí mãi mãi”. Khi scope thêm voice, SMS,
vector search, managed alerts hoặc AURA cam kết giao outcome thay khách, model
phải mở lại đúng category.

### 4.3 HITL variant

**Chọn Variant A — software coverage.** AURA cung cấp giám sát, cảnh báo và
workflow approval; BQL tự chịu trách nhiệm phê duyệt Directive. Vì vậy thời
gian BQL không nằm trong COGS của AURA. Tuy nhiên AURA vẫn chịu:

- QA 10% đầu ra LLM;
- review mẫu 10% ca incomplete;
- 2 giờ support/tháng.

Nếu sau này bán managed outcome và AURA phải xử lý mọi ca không hoàn thành,
phải chuyển sang Variant B. Đây là thay đổi mô hình kinh doanh, không chỉ là
thay một ô chi phí.

### 4.4 Overhead — hiển thị riêng, không giấu

R&D và sales overhead kế hoạch là **$250/tháng `ESTIMATE`**. Gross Margin dùng
Direct COGS, còn overhead được dùng cho góc nhìn full-loaded contribution:

| Góc nhìn | Chi phí/tháng | Margin ở giá $350 |
|---|---:|---:|
| Direct COGS | $93,95 | 73,2% GM |
| Full-loaded khi mới có 1 khách | $343,95 | 1,7% contribution margin |

Điều này tạo hai scale gate rõ ràng nếu pool $250 không đổi:

- Ít nhất **6 site active** để contribution margin gồm overhead đạt ≥60%.
- Ít nhất **12 site active** để giá $350 vẫn đạt `price ≥ 3 × full-loaded
  cost` sau khi phân bổ overhead.

Nếu không đạt các mốc này, phải tăng giá, giảm cost acquisition/R&D phân bổ
hoặc chấp nhận pilot là khoản đầu tư học tập có thời hạn. Không được trình bày
pilot một khách như mô hình đã full-loaded profitable.

## 5. Cost/Job và denominator check

```text
Direct Cost/Job = $93,954632 / 13.968 completed jobs
                = $0,006726 ≈ 175 VND/job

Sai nếu chia attempted = $93,954632 / 14.400
                       = $0,006525/job
```

Chia theo completed jobs làm Cost/Job cao hơn khoảng 3,1% so với cách chia
sai. Nếu completion tụt, mẫu số giảm đồng thời chi phí triage tăng; vì vậy
không thể giữ Cost/Job cố định khi stress test containment.

## 6. Giá sàn, giá trần và package đề xuất

### Giá sàn trực tiếp

```text
Giá sàn/job        = 3 × $0,006726 = $0,020179
Giá sàn/site/tháng = 3 × $93,954632 = $281,863896
                   ≈ 7,33 triệu VND
```

### Hai neo giá trần cần xác minh với buyer

| Neo | Giả định có thể kiểm chứng | Vùng 50–70% |
|---|---:|---:|
| Thời gian giám sát thường lệ | 2 giờ/ngày × 30 × $9/giờ = $540/tháng | $270–$378 |
| Chi phí fully-loaded một nhân sự vận hành | $700/tháng | $350–$490 |

Hai neo đều là `DISCOVERY_ESTIMATE`, không phải dữ liệu khách hàng. Vùng giao
nhau là **$350–$378/tháng**, nên chọn đáy vùng là $350 cho controlled pilot.
Trước hợp đồng phải hỏi BQL về giờ trực thực tế, loaded wage và chi phí xử lý
cảnh báo thủ công; nếu dữ liệu không xác nhận neo, phải đổi giá thay vì giữ số
cho đẹp.

### Package đề xuất

| Thành phần | Quyết định |
|---|---|
| Phí nền controlled pilot | **$350/site/tháng ≈ 9,10 triệu VND** |
| Bao gồm | 1 site, tối đa 5 tuyến active, dashboard BQL, audit log, Telegram/webhook, basic SLA/support, resident chat fair-use |
| Tuyến thứ 6 trở đi | **$50/tuyến-tháng `WTP_HYPOTHESIS`**; xác minh trong pilot |
| Billing unit | Site-month + active route-month vượt mức bao gồm |
| Không tính | Mỗi alert, mỗi cư dân, mỗi API call hoặc mỗi “thiệt hại tránh được” |
| Phạm vi | Controlled pilot; không phải enterprise HA/SLA package |

Giá $350 cao hơn sàn direct $282 và cho GM trực tiếp 73,2%. Mức $50/tuyến
tháng là giả thuyết expansion pricing, chưa phải kết quả willingness-to-pay.

## 7. Breakeven containment

Để sensitivity phản ánh chi phí người, mô hình tách:

```text
A  = 14.400 attempted jobs/tháng
r  = completion rate
C0 = $80,994632/tháng
     (direct cost luôn có, chưa gồm triage theo incomplete job)
h  = 10% sample × 2/60 giờ × $9 = $0,03/incomplete attempt
M  = $350/site/tháng
g  = 60% target GM

C(r) = C0 + A × (1-r) × h
GM(r) = (M - C(r)) / M
```

Giải `GM(r) ≥ 60%`:

```text
C0 + A(1-r)h ≤ M(1-g)
r ≥ 1 - [M(1-g) - C0] / (A×h)
r ≥ 1 - [$350×40% - $80,994632] / (14.400×$0,03)
r ≥ 86,34%
```

**Breakeven completion = 86,3%.** Base case 97% chỉ là estimate, nên trạng
thái checkpoint là `UNVERIFIED`, không phải PASS bằng evidence. Gate trước
pilot pricing: chạy replay hoặc lấy log đủ để đo completion theo đúng định
nghĩa Job ở Phần 1.

### Sensitivity tại giá $350/tháng

| Completion | Completed jobs | Direct COGS | Cost/Job | GM | Kết luận |
|---:|---:|---:|---:|---:|---|
| 50% | 7.200 | $296,99 | $0,04125 | 15,1% | Fail |
| 60% | 8.640 | $253,79 | $0,02937 | 27,5% | Fail |
| 70% | 10.080 | $210,59 | $0,02089 | 39,8% | Fail |
| 80% | 11.520 | $167,39 | $0,01453 | 52,2% | Fail |
| 90% | 12.960 | $124,19 | $0,00958 | 64,5% | Pass |
| 97% `ESTIMATE` | 13.968 | $93,95 | $0,00673 | 73,2% | Pass về số; chưa pass evidence |

## 8. Stress test và biến giết mô hình

| Kịch bản | Direct COGS | GM ở $350 | 3× direct floor | Kết luận |
|---|---:|---:|---:|---|
| Base, completion 97% estimate | $93,95 | 73,2% | $281,86 | Pass về số |
| Open-Meteo Professional $99 | $163,95 | 53,2% | $491,86 | Không được nâng tier mà giữ giá |
| HiveMQ managed Starter thay $3 self-host | $339,15 | 3,1% | $1.017,46 | Kiến trúc production làm gãy giá pilot |
| Cả Professional weather + managed MQTT | $409,15 | −16,9% | $1.227,46 | Bán càng nhiều càng lỗ trực tiếp |
| Mọi incomplete job đều cần 2 phút người xử lý | $210,59 | 39,8% | $631,78 | Variant A không còn đúng |
| Khách chỉ chấp nhận $175/tháng | $93,95 | 46,3% | $281,86 | Fail cả GM và 3× floor |

### The one number that kills us

**Realizable ARPU/Willingness-to-pay là biến giết mô hình nếu sai 2×.** Nếu
khách chỉ trả một nửa giả thuyết, $175 thay vì $350, GM còn 46,3% và giá thấp
hơn sàn trực tiếp. Biến kỹ thuật nguy hiểm nhất là lựa chọn MQTT: chuyển sang
HiveMQ managed ở mức giá công khai mà không repackage làm GM gần 0%.

Quyết định ứng phó:

1. Trong controlled pilot, giữ self-host Mosquitto có giám sát và không hứa
   enterprise HA/SLA.
2. Trước khi nâng SLA, xin quote tối thiểu hai phương án MQTT và reprice package.
3. Đo willingness-to-pay bằng phỏng vấn có neo giá $282/$350/$490, không hỏi
   chung chung “giá này có hợp lý không?”.
4. Nếu completion đo được dưới 86,3%, ưu tiên tăng reliability/containment;
   nếu không đạt sau gate kỹ thuật, tăng giá hoặc thu hẹp SLA thay vì sửa số.

## 9. Mapping vào workbook

### Tab `1_Cost_Job`

| Section | Nội dung điền |
|---|---|
| S1 — Job | Dùng nguyên định nghĩa Job ở Phần 1 |
| S2 — Volume | 5 tuyến; 14.400 attempted; 97% `ESTIMATE`; 13.968 completed |
| S3 — LLM | 420 calls; 2.000 cached + 3.000 fresh + 450 output/call; giá GPT-4o mini tại §3 |
| S4 — Speech | 0, lý do: text-only MVP |
| S5 — Infra | Open-Meteo $29; Render $13; Mosquitto $3; logs/backups $5 |
| S6 — Retry | 8%; $0,029232/tháng |
| S7 — HITL | Variant A; QA $12,60; triage $12,96; support $18; BQL approval $0 COGS có lý do |
| S8 — Overhead | $250/tháng `ESTIMATE`; hiển thị riêng direct và full-loaded |

### Tab `2_Pricing`

| Trường | Nội dung điền |
|---|---:|
| Direct Cost/Job | $0,006726 |
| Full-loaded Cost/Job, một khách | $0,024624 |
| 3× direct price floor | $281,863896/site/tháng |
| Proposed controlled-pilot price | $350/site/tháng |
| Direct GM | 73,1558% |
| Breakeven completion | 86,3414% |
| Current Eval comparison | 97% `ESTIMATE`; AURA measured result chưa có |

## 10. Checkpoint Phần 3

- [x] Đủ API, Infra, HITL, Retry và Overhead; direct và full-loaded tách rõ.
- [x] Mọi khoản $0 đều có lý do theo product/code scope.
- [x] Mẫu số là completed jobs.
- [x] Retry 8%, không để 0.
- [x] Chọn và giải thích HITL Variant A.
- [x] Giá API có nguồn và ngày kiểm tra.
- [x] Giá $350 ≥ 3 × direct Cost/Job và direct GM ≥60%.
- [x] GM không cao bất thường; cost stack và overhead được công khai.
- [x] Có sensitivity 50–90% và breakeven containment bằng đại số.
- [x] Có list-price/architecture/HITL/WTP stress cases.
- [ ] Xác minh giá Open-Meteo hiện hành tại customer checkout hoặc bằng quote.
- [ ] Đo completion rate bằng replay/pilot log của AURA; owner: Dương Tiến Dũng,
  deadline: trước khi chốt controlled-pilot contract.
- [ ] Thay token, retry, QA, support estimate bằng usage/billing log sau 30 ngày pilot.
- [ ] Xác minh hai price anchor và $50/route với ít nhất 5 cuộc phỏng vấn BQL.

## 11. Decision Note dùng trong One-Pager

> AURA có Direct Cost/Job $0,00673 trên 13.968 completed jobs/tháng ở base case
> 97% completion `ESTIMATE`; giá controlled pilot $350/site/tháng tương đương
> GM trực tiếp 73,2% và cao hơn sàn 3× direct cost là $282. Để giữ GM ≥60%,
> completion phải đạt ít nhất 86,3%; vì AURA chưa có replay/pilot result, mức
> 97% chưa được dùng như bằng chứng và hợp đồng chỉ được chốt sau measurement
> gate. Giá $350 được neo vào thời gian/nhân công vận hành nhưng hai neo vẫn là
> discovery estimate, còn managed MQTT hoặc willingness-to-pay thấp hơn 2× sẽ
> làm gãy mô hình và bắt buộc repackage/reprice.
