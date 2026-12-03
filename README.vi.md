# Enslop ✨

**Vì app của bạn trông vẫn chưa đủ giống sản phẩm do AI tạo ra.**

Enslop gồm **4 Agent Skills** giúp cố tình biến giao diện thành phong cách SaaS AI rất dễ nhận ra: gradient tím–xanh, glassmorphism, bento grid, nút bo tròn quá mức, copywriting sáo rỗng và animation thừa thãi.

> **Nhìn như AI làm. Nhưng phải chạy được.** Đây là parody về thẩm mỹ, không phải công cụ phá hỏng code, bảo mật, khả năng truy cập hay tính năng.

[English](README.md) · [Hướng dẫn cài đặt chi tiết](docs/INSTALL.vi.md) · [Chuẩn Agent Skills](https://agentskills.io/specification)

## Cài đặt nhanh bằng Skills CLI (khuyên dùng)

Chạy các lệnh sau trong **thư mục dự án muốn enslop**:

```bash
# Kiểm tra danh sách skill trên GitHub
npx skills add TNTKien/enslop --list

# Chọn skill và AI agent cần cài theo giao diện dòng lệnh
npx skills add TNTKien/enslop

# Chỉ cài enslop-max cho Claude Code và Codex
npx skills add TNTKien/enslop --skill enslop-max -a claude-code -a codex

# Cài enslop-max ở phạm vi người dùng (mọi dự án)
npx skills add TNTKien/enslop --skill enslop-max -g
```

Công cụ `npx skills` hiện yêu cầu **Node.js 22.20 trở lên**. Nó hỗ trợ cài skill cho nhiều AI coding agent: Claude Code, Codex, Cursor, Gemini CLI, OpenCode, GitHub Copilot... Không phải mọi giao diện chat dùng các model này đều tự động hỗ trợ cài skill từ GitHub.

### Claude Code (marketplace riêng)

```bash
claude plugin marketplace add TNTKien/enslop
claude plugin install enslop@enslop
```

Cách này cài **cả 4 skill** thông qua một plugin và sử dụng trực tiếp thư mục `skills/` hiện tại, không nhân bản file. Nếu chỉ muốn vài skill, nên dùng `npx skills`.

### Gemini CLI (trình cài đặt tích hợp)

```bash
gemini skills install https://github.com/TNTKien/enslop.git --path skills/enslop-max --scope workspace
```

Có thể thay `enslop-max` bằng `enslop-ui`, `enslop-copy`, `enslop-motion` để cài từng skill.

## Các skill

| Skill | Chức năng |
| --- | --- |
| [`enslop-ui`](skills/enslop-ui/SKILL.md) | Gradient, glassmorphism, bento grid, thẻ bo tròn, badge ✨ |
| [`enslop-copy`](skills/enslop-copy/SKILL.md) | Biến headline thành lời quảng cáo AI kiểu startup nhưng không bịa sự thật |
| [`enslop-motion`](skills/enslop-motion/SKILL.md) | Hover lift, shimmer, floating orb và animation có hỗ trợ reduced motion |
| [`enslop-max`](skills/enslop-max/SKILL.md) | Kết hợp cả ba, preset và Slop Meter tùy chọn |

Ba cấp độ: `1` đáng ngờ · `2` nhìn là biết AI · `3` nuclear slop (vẫn dùng được).

Các preset: `generic-ai-saas`, `glassy-startup`, `violet-dashboard`, `cosmic-ai`, `enterprise-template`.

## Ví dụ prompt

```text
Enslop app này ở mức 3, preset generic-ai-saas.
Tôi muốn UI trông như AI vibe-code trong một prompt, nhưng:
- Không đổi route, API, dữ liệu hoặc logic nghiệp vụ
- Không bịa tính năng, thống kê hoặc đánh giá người dùng
- Giữ nguyên responsive, accessibility và reduced motion
- Chạy các bài test sẵn có, báo chính xác những gì đã kiểm tra
```

## Slop Meter

```bash
python skills/enslop-max/scripts/slop_meter.py path/to/app
python skills/enslop-max/scripts/slop_meter.py path/to/app --json
```

Đường dẫn này áp dụng khi chạy **từ repo Enslop**. Khi cài skill vào dự án khác, script nằm trong **thư mục skill đã được cài**. Điểm 0–100 chỉ là thước đo hài hước dựa trên những đặc trưng UI/code, không dùng để xác nhận chất lượng hay tác giả AI.

## Kiểm thử và đóng gói

```bash
python scripts/validate_skills.py
python -m unittest discover -s tests -v
python scripts/package_skills.py
```

Lệnh cuối tạo `dist/<tên-skill>/skill.zip` riêng biệt cho cả 4 skill, tiện upload vào các trình cài đặt dạng ZIP (bao gồm một số giao diện ChatGPT/Claude). Không upload nguyên ZIP chứa nhiều skill vào trình nhập một skill.

CI GitHub Actions còn kiểm tra khả năng nhận diện của `npx skills`. Đọc [hướng dẫn tương thích chi tiết](docs/INSTALL.vi.md) nếu muốn cài thủ công trên Codex, Cursor, GitHub Copilot và OpenCode.

**Triết lý:** Make it look AI-generated. Keep it actually usable.
