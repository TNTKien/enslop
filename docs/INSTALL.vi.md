# Cài Enslop cho nhiều AI coding agent

Enslop dùng [chuẩn Agent Skills](https://agentskills.io/specification): mỗi skill nằm trong `skills/<tên-skill>/SKILL.md`, kèm thư mục `references/`, `scripts/`, `assets/` nếu cần. Chỉ duy trì **một bản gốc** của mỗi skill, tránh copy trùng nội dung cho từng AI.

## 1. Skills CLI (đề xuất)

Từ thư mục dự án cần chỉnh sửa:

```bash
# Xem 4 skill có sẵn trước khi cài
npx skills add TNTKien/enslop --list

# Cài tương tác, cho phép chọn skill và AI
npx skills add TNTKien/enslop

# Chỉ cài enslop-max cho một số AI agent
npx skills add TNTKien/enslop --skill enslop-max -a claude-code -a codex
npx skills add TNTKien/enslop --skill enslop-max -a cursor -a opencode
npx skills add TNTKien/enslop --skill enslop-max -a gemini-cli -a github-copilot

# Cài ở mức người dùng thay vì thư mục dự án
npx skills add TNTKien/enslop --skill enslop-max -g
```

Skills CLI hiện yêu cầu Node.js 22.20 trở lên. Dùng `npx skills list` để kiểm tra skill đã cài và `npx skills update` để kiểm tra phiên bản mới. Công cụ hỗ trợ nhiều agent, nhưng vẫn cần cài ứng dụng agent tương ứng trên máy.

## 2. Claude Code Plugin Marketplace

```bash
claude plugin marketplace add TNTKien/enslop
claude plugin install enslop@enslop
```

Cài **cả 4 skill** bằng plugin có sẵn trong `.claude-plugin/`; không cần copy file. Bên trong Claude Code có thể dùng `/plugin marketplace add ...`, `/plugin install ...`. Plugin tạo các lệnh skill có namespace như `/enslop:enslop-max`.

## 3. Gemini CLI

```bash
gemini skills install https://github.com/TNTKien/enslop.git --path skills/enslop-ui --scope workspace
gemini skills install https://github.com/TNTKien/enslop.git --path skills/enslop-max --scope workspace
```

Cài riêng từng skill. `--scope workspace` chỉ cài cho dự án hiện tại. Kiểm tra bằng `gemini skills list --all` hoặc `/skills list`.

## 4. Cài thủ công cho từng agent

Nếu không dùng được các trình cài ở trên, copy **toàn bộ** thư mục `skills/enslop-max/` (hoặc skill mong muốn) vào một trong các vị trí sau:

| Agent | Ví dụ thư mục skill trong dự án |
| --- | --- |
| Claude Code | `.claude/skills/enslop-max/` |
| OpenAI Codex | `.agents/skills/enslop-max/` |
| Cursor | `.cursor/skills/enslop-max/` |
| Gemini CLI | `.gemini/skills/enslop-max/` hoặc `.agents/skills/enslop-max/` |
| OpenCode | `.opencode/skills/enslop-max/` hoặc `.agents/skills/enslop-max/` |
| GitHub Copilot | `.github/skills/enslop-max/` hoặc `.agents/skills/enslop-max/` |

Không nên cài trùng một skill ở nhiều thư mục mà cùng một agent có thể quét. Các đường dẫn và tính năng có thể thay đổi theo phiên bản agent.

## 5. Dạng ZIP cho giao diện ChatGPT / Claude có hỗ trợ import

```bash
python scripts/package_skills.py
```

Kết quả gồm 4 file riêng, ví dụ `dist/enslop-max/skill.zip`. Mỗi ZIP chứa đúng một thư mục skill và toàn bộ file liên quan. Upload từng ZIP theo chức năng của sản phẩm; không upload một ZIP gộp nhiều skill. Khả năng upload tùy ứng dụng, gói dịch vụ và giao diện.

## Kiểm tra lỗi

- **Không hiện skill:** kiểm tra phiên bản agent, thư mục cài, tính năng Skills và quyền truy cập workspace. Có thể thử `npx skills add TNTKien/enslop --list`.
- **Script Slop Meter không chạy:** script nằm tại `scripts/slop_meter.py` *bên trong thư mục enslop-max đã cài*, không nhất thiết ở repo ứng dụng.
- **Không có Python hoặc terminal:** các skill vẫn dùng được theo hướng dẫn; Slop Meter là tùy chọn.
- **Muốn cập nhật:** dùng trình quản lý đã dùng để cài, tránh cài lặp bằng công cụ khác.

Kiểm thử mã nguồn Enslop:

```bash
python scripts/validate_skills.py
python -m unittest discover -s tests -v
python scripts/package_skills.py
```

Khả năng cài được không đồng nghĩa mọi AI sẽ tạo kết quả hoàn toàn giống nhau. Các skill không phụ thuộc vào một model cố định.
