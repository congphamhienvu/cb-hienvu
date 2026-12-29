"""Quản lý trợ lý theo dự án. Không truy cập các thư mục hồ sơ C&B."""
import argparse
from datetime import datetime, timezone
from difflib import SequenceMatcher
from itertools import combinations
import json
import os
import re
import sys
import tempfile
import unicodedata

sys.dont_write_bytecode = True
from tai_lieu import (HISTORY, REGISTRY, ROOT, STATUS, SYSTEM,
                      card, documents, paths, read, safe)

try:
    import tomllib
except ImportError:  # Python 3.9 và 3.10 trên macOS
    tomllib = None

FIELDS = ("title", "task", "scope", "rule", "example")
DEFAULT = """## Thực hiện

1. Xác định yêu cầu, phạm vi và kỳ cần xử lý. Chỉ dùng phần dữ liệu được giao.
2. Áp dụng quy tắc trong hồ sơ trợ lý. Nếu thiếu căn cứ, nêu phần còn thiếu và chỉ tiếp tục các phần độc lập.
3. Trả kết quả kèm nguồn, ngoại lệ và việc cần xác nhận. Không tự duyệt, sửa nguồn hoặc gửi ra ngoài.
"""


def require(test, msg):
    if not test:
        raise ValueError(msg)


def valid_id(slug):
    require(isinstance(slug, str) and len(slug) <= 64 and
            re.fullmatch(r"cb-[a-z0-9]+(?:-[a-z0-9]+)*", slug),
            "Mã cần có dạng cb-ten-tro-ly, viết thường không dấu.")
    return slug


def norm(s):
    text = unicodedata.normalize("NFD", s.lower().replace("đ", "d"))
    return " ".join(re.findall("[a-z0-9]+", "".join(c for c in text if not unicodedata.combining(c))))


def validate(rows):
    ids, names, tasks = set(), set(), set()
    for row in rows:
        require(set(row) == set(FIELDS) | {"id", "status"}, "Sai trường trong danh mục.")
        slug = valid_id(row["id"])
        require(slug not in ids, f"Mã trùng {slug}.")
        require(row["status"] in STATUS, f"Sai trạng thái {slug}.")
        for key in FIELDS:
            text = row[key]
            require(isinstance(text, str) and text.strip() and text.isprintable()
                    and len(text) <= (90 if key == "title" else 950),
                    f"{slug} cần trường {key} hợp lệ, trên một dòng.")
        name, task = norm(row["title"]), norm(row["task"])
        require(name and name not in names, f"Trùng hoặc thiếu tên trợ lý {slug}.")
        require(task and task not in tasks, f"Trùng hoặc thiếu nhiệm vụ của {slug}.")
        ids.add(slug)
        names.add(name)
        tasks.add(task)
    require(SYSTEM.issubset({x["id"] for x in rows if x["status"] == "active"}),
            "Cần giữ hai skill quản lý và điều phối hoạt động.")


def overlap(rows):
    for a, b in combinations(rows, 2):
        def score(key):
            return SequenceMatcher(None, norm(a[key]), norm(b[key])).ratio()
        if score("task") >= 0.72 or score("title") >= 0.85:
            print(f'Cần xem lại nhiệm vụ gần giống giữa {a["id"]} và {b["id"]}.')


def encoded(text):
    return json.dumps(text, ensure_ascii=False)


def configuration(row, old=None, workflow=None, previous_title=None):
    slug = row["id"]
    code = slug.replace("-", "_")
    task = encoded(row["task"])
    if old:
        skill, agent = old
        if row["title"] != previous_title:
            skill = re.sub(r"(?m)^# .+$", lambda _: "# " + row["title"], skill, count=1)
        if workflow is None:
            return (re.sub(r"(?m)^description: .+$", lambda _: "description: " + task, skill, count=1),
                    re.sub(r"(?m)^description = .+$", lambda _: "description = " + task, agent, count=1))
        agent = re.sub(r"(?m)^description = .+$", lambda _: "description = " + task, agent, count=1)
    else:
        instructions = (
            f"Đọc AGENTS.md, 04_Tro_ly/{slug}/README.md và .agents/skills/{slug}/SKILL.md. "
            "Chỉ dùng dữ liệu trong phạm vi được phép. Mặc định chỉ báo cáo bằng tiếng Việt. "
            "Không sửa bản gốc, tự phê duyệt, khai nộp, gửi dữ liệu ra ngoài hay gọi agent khác.")
        agent = f"name = {encoded(code)}\ndescription = {task}\ndeveloper_instructions = {encoded(instructions)}\n"
    body = DEFAULT if workflow is None else workflow.strip()
    require(body and not body.startswith("---"), "Cung cấp nội dung quy trình, bỏ phần YAML.")
    skill = (f"---\nname: {slug}\ndescription: {task}\n---\n\n# {row['title']}\n\n"
             f"Đọc AGENTS.md và 04_Tro_ly/{slug}/README.md trước khi xử lý.\n\n{body}\n")
    return skill, agent


def check_config(row, skill, agent):
    slug = row["id"]
    require(skill.startswith(f"---\nname: {slug}\ndescription: {encoded(row['task'])}\n---\n")
            and skill.split("\n---\n", 1)[1].strip(), f"Hãy kiểm tra SKILL.md của {slug}.")
    if slug in SYSTEM:
        return
    code = slug.replace("-", "_")
    if tomllib:
        conf = tomllib.loads(agent)
        require(conf.get("name") == code and conf.get("description") == row["task"] and
                f"{slug}/SKILL.md" in conf.get("developer_instructions", ""),
                f"TOML không khớp {slug}.")
    else:
        require(agent.startswith(f"name = {encoded(code)}\ndescription = {encoded(row['task'])}\n")
                and "developer_instructions = " in agent and f"{slug}/SKILL.md" in agent,
                f"Cần kiểm tra cấu hình {code}.")


def files_for(row):
    skill, agent = paths(row)
    return read(skill), None if row["id"] in SYSTEM else read(agent)


def check(rows, generated=True):
    validate(rows)
    for row in rows:
        check_config(row, *files_for(row))
        if row["id"] not in SYSTEM:
            other = dict(row, status="paused" if row["status"] == "active" else "active")
            for path in paths(other):
                require(not safe(path).exists(), f"Cấu hình trùng tại {path.relative_to(ROOT)}.")
        if row["status"] == "archived":
            require(not safe(card(row["id"])).exists(), f'Còn hướng dẫn đã lưu trữ {row["id"]}.')
    expected = {p for row in rows for p in paths(row) if row["id"] not in SYSTEM or p.name == "SKILL.md"}
    for folder, pattern in [(ROOT/".agents/skills", "cb-*/SKILL.md"),
                            (ROOT/".codex/agents", "cb_*.toml")]:
        for path in safe(folder).glob(pattern):
            require(path in expected, f"Cấu hình ngoài danh mục {path.relative_to(ROOT)}.")
    if generated:
        for path, text in documents(rows).items():
            require(safe(path).is_file() and read(path) == text,
                    f"Chưa đồng bộ {path.relative_to(ROOT)}. Kiểm tra thay đổi riêng trước khi chạy sync.")


def write_file(path, text):
    safe(path)
    if text is None:
        path.unlink(missing_ok=True)
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as temp:
        tmp = temp.name
        temp.write(text.encode("utf-8"))
    try:
        os.chmod(tmp, 0o600 if HISTORY in path.parents else 0o644)
        os.replace(tmp, path)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)


def apply(rows, updates):
    updates[REGISTRY] = json.dumps(rows, indent=2, ensure_ascii=False) + "\n"
    updates.update(documents(rows))
    before = {path: read(path) if safe(path).exists() else None for path in updates}
    touched = []
    try:
        for path, text in updates.items():
            if before[path] != text:
                write_file(path, text)
                touched.append(path)
        check(rows)
    except BaseException:
        for path in reversed(touched):
            write_file(path, before[path])
        raise
    for path in touched:
        if updates[path] is None and path.parent.name.startswith("cb-"):
            try:
                path.parent.rmdir()  # Chỉ dọn thư mục đã trống
            except OSError:
                pass


def history(slug):
    folder = safe(HISTORY / slug)
    return sorted(p.stem for p in folder.glob("*.json") if re.fullmatch(r"[0-9]{20}", p.stem))


def change(args, rows):
    slug = valid_id(args.id)
    require(slug not in SYSTEM, "Quản lý và điều phối là hai skill của phiên chính, chỉ quản lý agent nghiệp vụ.")
    action = args.action
    item = next((r for r in rows if r["id"] == slug), None)
    updates = {}
    if action == "create":
        require(not item, f"Đã có {slug}. Kiểm tra danh sách hoặc dùng restore.")
        row = {"id": slug, "status": "active", **{k: getattr(args, k) for k in FIELDS}}
        rows.append(row)
        validate(rows)
        targets = [*paths(row), card(slug), *paths(dict(row, status="paused"))]
        for path in targets:
            require(not safe(path).exists(), f"Đã có {path.relative_to(ROOT)}.")
        config = configuration(row, workflow=args.workflow)
    else:
        require(item, f"Không tìm thấy {slug}.")
        row = item.copy()
        config = files_for(row)
        if action in ("edit", "rollback"):
            require(row["status"] == "active", "Bật lại trợ lý trước khi chỉnh sửa.")
            if action == "edit":
                row.update({k: getattr(args, k) for k in FIELDS if getattr(args, k) is not None})
                config = configuration(row, config, args.workflow, item["title"])
            else:
                require(args.version in history(slug), "Không tìm thấy phiên bản của trợ lý.")
                saved = json.loads(read(HISTORY / slug / (args.version + ".json")))
                row = saved["row"]
                require(row.get("id") == slug and row.get("status") == "active", "Sai phiên bản.")
                config = saved["skill"], saved["agent"]
            require(row != item or config != files_for(item), "Chưa có thay đổi.")
            version = datetime.now(timezone.utc).strftime("%Y%m%d%H%M%S%f")
            backup = safe(HISTORY / slug / (version + ".json"))
            require(not backup.exists(), "Mã phiên bản đã tồn tại.")
            skill, agent = files_for(item)
            updates[backup] = encoded(dict(row=item, skill=skill, agent=agent)) + "\n"
        else:
            if action == "pause":
                require(row["status"] == "active", "Trợ lý hiện không hoạt động.")
                row["status"] = "paused"
            elif action == "delete":
                require(args.confirm == slug, "Chỉ lưu trữ sau xác nhận đúng mã bằng --confirm ID.")
                require(row["status"] != "archived", "Trợ lý đã được lưu trữ.")
                row["status"] = "archived"
                updates[card(slug)] = None
            elif action == "restore":
                require(row["status"] != "active", "Trợ lý đang hoạt động.")
                row["status"] = "active"
        rows[rows.index(item)] = row
        if paths(row) != paths(item):
            updates.update({p: None for p in paths(item)})
    validate(rows)
    check_config(row, *config)
    updates.update(zip(paths(row), config))
    apply(rows, updates)
    print(f"{slug} · {STATUS[row['status']]}. Đã cập nhật danh mục và kiểm tra cấu hình.")
    if action in ("edit", "rollback"):
        print(f"Bản trước thay đổi {version}.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    for action in ("list", "check", "sync", "create", "edit", "pause", "delete", "restore", "history", "rollback"):
        sub = commands.add_parser(action)
        if action not in ("list", "check", "sync"):
            sub.add_argument("id", type=lambda s: s.replace("_", "-"))
        if action in ("create", "edit"):
            for key in FIELDS:
                sub.add_argument("--" + key, required=action == "create")
            sub.add_argument("--workflow")
        if action == "delete":
            sub.add_argument("--confirm")
        if action == "rollback":
            sub.add_argument("--version", required=True)
    args = parser.parse_args()
    rows = json.loads(read(REGISTRY))
    validate(rows)
    action = args.action
    if action == "list":
        for row in rows:
            print(row["id"], row["title"], STATUS[row["status"]], row["task"], sep=" · ")
        return
    if action == "history":
        print("\n".join(history(valid_id(args.id))) or "Chưa có bản cũ trên máy.")
        return
    check(rows, generated=action != "sync")
    if action == "sync":
        apply(rows, {})
    if action in ("check", "sync"):
        print(f"Đã kiểm tra {len(rows)} mục và tài liệu.")
        if not tomllib:
            print("Đã kiểm tra trường TOML cơ bản. Dùng Python 3.11+ để phân tích cú pháp đầy đủ.")
    else:
        change(args, rows)
    overlap(rows)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, TypeError, KeyError) as error:
        sys.exit(f"Không thể hoàn thành. {error}")
