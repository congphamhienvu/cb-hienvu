"""Các tài liệu dùng chung cho danh mục trợ lý. Không đọc tệp nghiệp vụ."""
import html
import json
from pathlib import Path
from xem_truoc import preview

ROOT = Path(__file__).resolve().parents[4]
MANAGER = ROOT / ".agents/skills/cb-quan-ly-agent"
REGISTRY = MANAGER / "danh_sach.json"
PROFILES = ROOT / "04_Tro_ly"
HISTORY = ROOT / ".lich_su_tro_ly"
SYSTEM = {"cb-quan-ly-agent", "cb-dieu-phoi"}
STATUS = {"active": "Đang dùng", "paused": "Tạm ngưng", "archived": "Đã lưu trữ"}
START = "<!-- cb:tro-ly -->"
END = "<!-- /cb:tro-ly -->"


def paths(row):
    slug = row["id"]
    if row["status"] == "active":
        return (ROOT / ".agents/skills" / slug / "SKILL.md",
                ROOT / ".codex/agents" / (slug.replace("-", "_") + ".toml"))
    folder = MANAGER / "kho" / slug
    return folder / "quy_trinh.md", folder / "cau_hinh.toml"


def card(slug):
    return PROFILES / slug / "README.md"


def safe(path):
    """Không đi qua liên kết trong vùng cấu hình, kể cả liên kết hỏng."""
    node = ROOT
    for part in path.relative_to(ROOT).parts:
        node = node / part
        if part in ("..", ".") or node.is_symlink():
            raise ValueError(f"Đường dẫn không hợp lệ trong cấu hình {node}")
    return path


def read(path):
    return safe(path).read_text(encoding="utf-8")


def markdown(text):
    return html.escape(text, quote=False).replace("&amp;", "&").replace("|", "&#124;")


def profile(row):
    slug = row["id"]
    title, task, scope, rule, example = (
        markdown(row[key]) for key in ("title", "task", "scope", "rule", "example"))
    status = STATUS[row["status"]]
    if row["status"] == "paused":
        example = f"Bật lại trợ lý {slug} giúp tôi."
        usage = "Tạm ngưng. Bạn có thể bật lại bằng câu lệnh dưới đây."
    else:
        example = example.replace("{V}", "12/2026")
        usage = f"Bạn có thể gọi bằng lời hoặc dùng skill `${slug}`."
    return f"""# {title}

**{status}** · {slug}

{task}

## Dữ liệu được dùng

{scope}

## Quy tắc làm việc

{rule}

## Cách dùng

{usage}

> {example}

Đổi tháng trong ví dụ nếu cần. Khi muốn sửa, hãy mô tả yêu cầu trong Codex để cập nhật cả danh sách và hướng dẫn.

[Danh sách trợ lý](../../README.md#danh-sách-trợ-lý) · [Trang bắt đầu](../../Bat_dau.html#tro-ly)
"""


def replace_block(path, content):
    text = read(path)
    if text.count(START) != 1 or text.count(END) != 1 or text.index(END) < text.index(START):
        raise ValueError(f"Thiếu mốc danh mục trong {path.name}. Không ghi đè.")
    return text.split(START)[0] + START + "\n" + content + "\n" + END + text.split(END)[1]


def documents(rows):
    """Dùng cùng một danh sách cho thư mục, hướng dẫn, điều phối và trang ngoại tuyến."""
    result = {}
    route = ["| Trợ lý | Skill | Khi nào dùng | Phạm vi |",
             "|---|---|---|---|"]
    listing = ["| Trợ lý | Trạng thái | Câu lệnh ví dụ |", "|---|---|---|"]
    for row in rows:
        slug = row["id"]
        state = row["status"]
        title = markdown(row["title"])
        if state == "archived":
            continue
        result[card(slug)] = profile(row)
        link = f'[{title}](04_Tro_ly/{slug}/README.md)'
        example = markdown(row["example"]).replace("{V}", "12/2026")
        if state == "active":
            route.append(f'| {title} | {slug} | {markdown(row["task"])} | {markdown(row["scope"])} |')
        else:
            example = f"Bật lại {slug} giúp tôi."
        listing.append(f"| {link} | {STATUS[state]} | {example} |")
    result[ROOT / "AGENTS.md"] = replace_block(ROOT / "AGENTS.md", "\n".join(route))
    result[ROOT / "README.md"] = replace_block(ROOT / "README.md", "\n".join(listing))
    data = json.dumps(rows, ensure_ascii=False, indent=2).replace("<", r"\u003c")
    block = '<script type="application/json" id="assistants">\n' + data + '\n</script>'
    # Chỉ nhúng sổ tay, mẫu trống và hồ sơ trợ lý đã sinh. Không quét kho nghiệp vụ.
    guides = [
        preview("handbook", result[ROOT / "README.md"]),
        preview("columns", read(ROOT / ".huong_dan/Mau_cot.md")),
        preview("rules", read(ROOT / ".huong_dan/Mau_thiet_lap.md")),
        preview("period", read(ROOT / ".huong_dan/Phieu_ky.md")),
    ]
    guides.extend(preview(row["id"], result[card(row["id"])])
                  for row in rows if row["status"] != "archived")
    result[ROOT / "Bat_dau.html"] = replace_block(ROOT / "Bat_dau.html", "\n".join([block, *guides]))
    return result
