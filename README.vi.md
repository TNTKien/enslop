# Enslop — biến app thành AI slop một cách có chủ đích

**Unslop? Không. Chúng ta slop ngược lại.**

Một bộ 4 AI Agent Skills để cố tình biến một ứng dụng thành giao diện có đầy đủ dấu hiệu đặc trưng của các app được AI vibe-code: gradient tím/xanh, glassmorphism, bento cards, nút bo tròn thái quá, nội dung marketing sáo rỗng và animation chẳng để làm gì.

Đây là một dự án **parody**. Mục tiêu là làm app trông “AI-generated” chứ không phá chức năng, tạo ra lỗ hổng hay bịa tính năng/số liệu.

## 4 skill

| Skill | Chức năng |
| --- | --- |
| `enslop-ui` | Slop giao diện: bento grid, gradient, thẻ bo tròn, badge ✨ |
| `enslop-copy` | Slop câu chữ: “nâng tầm trải nghiệm”, “khám phá tương lai”, “seamless” |
| `enslop-motion` | Slop hiệu ứng: card bay lên, shimmer, orb phát sáng, scroll reveal |
| `enslop-max` | Kết hợp cả ba, chọn preset, chấm điểm trước/sau bằng **Slop Meter** |

## Ba cấp độ

1. **Suspicious** — Đẹp một cách đáng ngờ: mới 2–3 dấu hiệu slop trên mỗi trang.
2. **Obvious AI** — Nhìn cái biết ngay template AI: 4–6 dấu hiệu. Mức mặc định.
3. **Nuclear Slop** — Gradient, glow, pill và badge phủ kín; vẫn phải đọc được và sử dụng được.

## Các preset cho Enslop Max

- `generic-ai-saas`: startup AI tím–xanh kinh điển.
- `glassy-startup`: glassmorphism tới mức thấy cả… tương lai.
- `violet-dashboard`: dashboard AI với các ô thống kê bo tròn.
- `cosmic-ai`: ánh sáng vũ trụ, neon và aura.
- `enterprise-template`: giao diện SaaS doanh nghiệp vô cùng an toàn và vô cùng nhàm.

## Ví dụ prompt

```text
Enslop repo này ở cấp độ 3, preset generic-ai-saas.
Tôi muốn nhìn cái là nhận ra app do AI vibe-code:
- Gradient tím/xanh, card bo tròn quá mức, glassmorphism và pill badge ✨
- Copywriting kiểu startup AI, nhưng không bịa số liệu, tính năng hoặc đánh giá
- Microinteraction, shimmer, hover lift và background orb
Giữ nguyên mọi chức năng, route, API, responsive và accessibility.
Cuối cùng chạy build/test có sẵn rồi báo Slop Score trước và sau.
```

## Cài đặt

Mã nguồn của từng skill nằm tại `skills/<tên-skill>/`. Cài từng thư mục theo hướng dẫn của công cụ AI bạn dùng. Nếu cần file ZIP, đóng gói **từng skill riêng** thành `skill.zip`; không upload nguyên repo như một skill.

## Chấm điểm Slop

```bash
python skills/enslop-max/scripts/slop_meter.py path/to/app
python skills/enslop-max/scripts/slop_meter.py path/to/app --json
```

Điểm từ **0–100** chỉ là bộ đếm các dấu hiệu như gradient, blur, emoji, từ ngữ buzzword, motion... không phải tiêu chuẩn chất lượng giao diện.

## Triết lý

> **Make it look AI-generated. Keep it actually usable.**

Các skill cố tình “xấu” về mặt thẩm mỹ đại trà, nhưng không cố tình làm code dở, tạo lỗ hổng, làm app chậm, giả thống kê, hoặc đánh lừa người dùng.
