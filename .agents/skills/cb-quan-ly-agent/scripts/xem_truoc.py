"""Kết xuất các mẫu hướng dẫn có sẵn để đọc được cả khi mở Bat_dau.html bằng file://."""
from html import escape, unescape
import re


# Chỉ chuyển các liên kết nội bộ đã biết thành thao tác trên trang.
ACTIONS = {
    "Bat_dau.html": "home",
    "Bat_dau.html#tro-ly": "roles",
    "Bat_dau.html#tai-lieu": "documents",
    "04_Tro_ly/": "roles",
    ".huong_dan/Mau_thiet_lap.md": "rules",
    ".huong_dan/Phieu_ky.md": "period",
    ".huong_dan/Mau_cot.md": "columns",
    ".agents/skills/cb-quan-ly-agent/SKILL.md": "roles",
    "../../README.md#danh-sách-trợ-lý": "handbook",
    "../../Bat_dau.html#tro-ly": "roles",
}
TOKEN = re.compile(r"\[([^\]]+)\]\(([^)]+)\)|\*\*(.+?)\*\*|`([^`]+)`")


def inline(text):
    """Cho phép định dạng chữ cơ bản. Không thực thi HTML hoặc URL trong tài liệu."""
    def plain(value):
        return escape(unescape(value), quote=False)

    out, cursor = [], 0
    for match in TOKEN.finditer(text):
        out.append(plain(text[cursor:match.start()]))
        label, link, bold, code = match.groups()
        if code:
            out.append(f"<code>{plain(code)}</code>")
        elif bold:
            out.append(f"<strong>{inline(bold)}</strong>")
        else:
            action = ACTIONS.get(link)
            role = re.fullmatch(r"04_Tro_ly/(cb-[a-z0-9-]+)/README\.md", link)
            if role:
                action = role[1]
            if action:
                out.append(f'<button type="button" data-open="{action}">{plain(label)}</button>')
            else:
                out.append(plain(label))
        cursor = match.end()
    out.append(plain(text[cursor:]))
    return "".join(out)


def table(lines):
    rows = [[s.strip() for s in line.strip("|").split("|")] for line in lines]
    labels = rows[0]
    header = "".join(f'<th scope="col">{inline(label)}</th>' for label in labels)
    body = []
    for row in rows[2:]:
        cells = "".join(f"<td>{inline(value)}</td>" for value in row)
        body.append(f"<tr>{cells}</tr>")
    width = "wide" if len(labels) > 4 else "short"
    return (f'<div class="doc-grid {width}" tabindex="0" role="region" '
            f'aria-label="{escape(labels[0])}"><table><thead><tr>{header}</tr></thead>'
            f'<tbody>{"".join(body)}</tbody></table></div>')


def preview(key, source):
    """Định dạng các khối trong sổ tay và biểu mẫu của dự án."""
    lines = source.splitlines()
    out = [f'<template id="doc-{key}">']
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        i += 1
        if not line or line.startswith("<!--"):
            continue
        if line.startswith("```"):
            start = i
            while i < len(lines) and not lines[i].startswith("```"):
                i += 1
            out.append('<pre class="tree">' + escape("\n".join(lines[start:i])) + "</pre>")
            i += 1
        elif line.startswith("|"):
            start = i - 1
            while i < len(lines) and lines[i].startswith("|"):
                i += 1
            out.append(table(lines[start:i]))
        elif line.startswith("#"):
            level = min(4, len(line) - len(line.lstrip("#")) + 1)
            out.append(f'<h{level}>{inline(line.lstrip("# "))}</h{level}>')
        elif line.startswith("> "):
            out.append(f"<blockquote>{inline(line[2:])}</blockquote>")
        elif line.startswith("- ") or re.match(r"^\d+\. ", line):
            tag = "ul" if line.startswith("- ") else "ol"
            marker = re.compile(r"^- " if tag == "ul" else r"^\d+\. ")
            out.append("<" + tag + ">")
            i -= 1
            while i < len(lines) and marker.match(lines[i]):
                item = marker.sub("", lines[i])
                if item.startswith("[ ] "):
                    item = "☐ " + item[4:]
                out.append(f"<li>{inline(item)}</li>")
                i += 1
            out.append("</" + tag + ">")
        else:
            out.append(f"<p>{inline(line)}</p>")
    out.append("</template>")
    return "\n".join(out)
