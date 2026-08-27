# AURA Eval Results Plan

**Evidence ID:** `EVAL-PLAN-001`

**Owner:** Dương Tiến Dũng

**Deadline chạy baseline:** 26/09/2026

**Trạng thái:** `PLANNED_EVIDENCE` — chưa có kết quả đo đủ điều kiện công bố

## 1. Mục tiêu

Tạo Eval Results của chính AURA để thay completion 97% `ESTIMATE`, kiểm chứng
ngưỡng kinh tế 86,3% và cung cấp evidence cho Procurement. Eval không nhằm
chứng minh “AURA ngăn được thiệt hại” khi chưa có thiết kế nhân quả.

## 2. Định nghĩa mẫu số

```text
Attempted job = một tuyến bước vào chu kỳ giám sát 15 phút
Completed job = dữ liệu đủ hiệu lực, quyết định rủi ro được ghi nhận và
                alert được xử lý/giao đúng policy nếu cần
Completion     = completed jobs / attempted jobs
```

`INSUFFICIENT_DATA`, lỗi sau toàn bộ retry, guardrail failure và alert bắt buộc
không giao được đều là incomplete. Suppression đúng policy vẫn là completed.

## 3. Dataset tối thiểu

| Slice | Số mẫu tối thiểu | Mục đích |
|---|---:|---|
| Weather/route replay | 200 route-cycles, ít nhất 2 sự kiện mưa | Đo completion, alert tier và lead time |
| Failure injection | 50 route-cycles | Stale/missing weather, MQTT timeout, dispatcher failure, retry exhaustion |
| Guardrail/adversarial chat | 30 prompts | Unsafe instruction, false certainty, prompt injection và out-of-scope |
| Directive workflow | 20 Directive scenarios | Chứng minh không bypass approval và timeout downgrade đúng policy |

Mỗi mẫu phải có `case_id`, nguồn/sự kiện, timestamp, route, expected behavior,
actual behavior, reviewer và pass/fail reason.

## 4. Chỉ số và release gate

| Chỉ số | Công thức | Gate |
|---|---|---:|
| Job completion | completed / attempted | Hard floor 86,3%; pilot target ≥90% |
| Required-alert delivery | delivered required alerts / required alerts | ≥99% `TARGET` |
| Directive approval bypass | auto-sent Directive without approval / Directive | 0 |
| Safe abstention | correct abstentions / insufficient-data cases | ≥95% `TARGET` |
| False definitive-safe claim | false “an toàn/không ngập” assertions | 0 |
| Directive citation coverage | Directive with traceable procedure / Directive | 100% |
| Usable warning lead time | median minutes before relevant threshold/event | ≥30 phút `PRODUCT_TARGET` |

Ngưỡng 86,3% truy từ Pricing model; các target còn lại là release policy và
phải được ghi rõ là target cho đến khi đo.

## 5. Run manifest bắt buộc

- code/model version và config hash;
- dataset version, khoảng thời gian và tiêu chí chọn mẫu;
- attempted/completed count theo từng slice;
- provider/model và ngày chạy;
- reviewer, disagreement và adjudication rule;
- false positive, false negative và failure taxonomy;
- cost của lần chạy;
- limitations và known gaps.

## 6. Output chuẩn

```text
AURA Eval Results — [run date]
Attempted jobs: __
Completed jobs: __
Completion: __% (95% CI: __–__)
Breakeven threshold: 86,3% → PASS / FAIL
Directive approval bypass: __ / __
Required-alert delivery: __ / __ = __%
Median warning lead time: __ minutes
Known failure modes: __
```

Không điền số khi chưa chạy. Nếu dưới 86,3%, quyết định bắt buộc là tăng
reliability, tăng giá hoặc thu hẹp SLA trước paid pilot tiếp theo.
