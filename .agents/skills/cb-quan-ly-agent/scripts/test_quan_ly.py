"""Kiểm thử trên bản sao cấu hình. Không sao chép dữ liệu nghiệp vụ."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().with_name("quan_ly.py")
ROOT = SCRIPT.parents[4]
MANAGER = SCRIPT.parent.parent.relative_to(ROOT)
NEW = "cb-thu-nghiem"
CREATE = ["create", NEW, "--title", "Thử nghiệm", "--task", "Kiểm tra dữ liệu giả định.",
          "--scope", "Dữ liệu giả.", "--rule", "Chỉ báo cáo.", "--example", "Làm thử."]


class ManagerTests(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.root = Path(scratch.name)
        files = ["AGENTS.md", "README.md", "Bat_dau.html", str(MANAGER / "danh_sach.json"),
                 ".huong_dan/Mau_thiet_lap.md", ".huong_dan/Phieu_ky.md", ".huong_dan/Mau_cot.md"]
        for pattern in (".agents/skills/cb-*/SKILL.md", ".codex/agents/cb_*.toml",
                        "04_Tro_ly/cb-*/README.md", str(MANAGER / "kho/cb-*/quy_trinh.md"),
                        str(MANAGER / "kho/cb-*/cau_hinh.toml"), str(MANAGER / "scripts/*.py")):
            files.extend(f.relative_to(ROOT) for f in ROOT.glob(pattern))
        for name in files:
            dst = self.root / name
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / name, dst)
        self.marker = self.root / "03_Cong_Luong/2000-01/02_Tinh_luong/du-lieu-gia.txt"
        self.marker.parent.mkdir(parents=True)
        self.marker.write_text("không thay đổi", encoding="utf-8")

    def call(self, *args, ok=True):
        proc = subprocess.run([sys.executable, str(self.root / SCRIPT.relative_to(ROOT)), *args],
                              cwd=self.root, text=True, capture_output=True)
        self.assertEqual(proc.returncode == 0, ok, proc.stderr or proc.stdout)
        self.assertEqual(self.marker.read_text(encoding="utf-8"), "không thay đổi")
        return proc.stdout

    def test_create_edit_and_rollback(self):
        self.call(*CREATE)
        skill = self.root / ".agents/skills" / NEW / "SKILL.md"
        agent = self.root / ".codex/agents/cb_thu_nghiem.toml"
        profile = self.root / "04_Tro_ly" / NEW / "README.md"
        originals = [file.read_bytes() for file in (skill, agent, profile)]
        self.call("edit", NEW, "--rule", "Dùng tiếng Việt.", "--task", 'Thử quy tắc "mới".',
                  "--workflow", "## Thử mới\n\nĐối chiếu chi tiết.")
        self.assertIn("Thử mới", skill.read_text(encoding="utf-8"))
        self.assertIn("Dùng tiếng Việt.", profile.read_text(encoding="utf-8"))
        version = self.call("history", NEW).strip()
        self.call("rollback", NEW, "--version", version)
        self.assertEqual(originals, [file.read_bytes() for file in (skill, agent, profile)])
        self.assertEqual(len(self.call("history", NEW).splitlines()), 2)
        self.call("check")

    def test_edit_existing_agent(self):
        registry = json.loads((self.root / MANAGER / "danh_sach.json").read_text(encoding="utf-8"))
        row = next((r for r in registry if r["status"] == "active" and
                    r["id"] not in {"cb-quan-ly-agent", "cb-dieu-phoi"}), None)
        if not row:
            self.skipTest("Không có trợ lý nghiệp vụ đang hoạt động.")
        slug = row["id"]
        key = slug.replace("-", "_")
        paths = [self.root / ".agents/skills" / slug / "SKILL.md",
                 self.root / ".codex/agents" / (key + ".toml"),
                 self.root / "04_Tro_ly" / slug / "README.md"]
        before = [p.read_bytes() for p in paths]
        self.call("edit", key, "--title", "Đề mục minh họa", "--rule", "Báo các dòng trống.")
        self.assertIn("# Đề mục minh họa", paths[0].read_text(encoding="utf-8"))
        self.assertIn(f"04_Tro_ly/{slug}/README.md", paths[1].read_text(encoding="utf-8"))
        self.assertIn("Báo các dòng trống.", paths[2].read_text(encoding="utf-8"))
        self.call("rollback", slug, "--version", self.call("history", slug).strip())
        self.assertEqual(before, [p.read_bytes() for p in paths])

    def test_pause_archive_and_restore(self):
        self.call(*CREATE)
        profile = self.root / "04_Tro_ly" / NEW / "README.md"
        agent = self.root / ".codex/agents/cb_thu_nghiem.toml"
        skill = self.root / ".agents/skills" / NEW / "SKILL.md"
        original = [p.read_bytes() for p in (agent, skill, profile)]
        self.call("pause", NEW)
        self.assertFalse(agent.exists() or skill.exists())
        self.assertIn("Tạm ngưng", profile.read_text(encoding="utf-8"))
        self.assertNotIn(NEW, (self.root / "AGENTS.md").read_text(encoding="utf-8"))
        self.call("restore", NEW)
        self.call("delete", NEW, ok=False)
        self.call("delete", NEW, "--confirm", "cb-excel", ok=False)
        self.assertTrue(agent.exists())
        for start in ("active", "paused"):
            if start == "paused":
                self.call("pause", NEW)
            self.call("delete", NEW, "--confirm", NEW)
            self.assertFalse(agent.exists() or skill.exists() or profile.exists())
            self.assertNotIn(NEW, (self.root / "README.md").read_text(encoding="utf-8"))
            self.assertIn("Đã lưu trữ", self.call("list"))
            self.call("restore", NEW)
            self.assertEqual(original, [p.read_bytes() for p in (agent, skill, profile)])
        self.call("check")

    def test_reject_duplicates_paths_and_drift(self):
        self.call(*CREATE)
        self.call(*CREATE, ok=False)
        self.call("create", "cb-ban-sao", *CREATE[2:], ok=False)
        self.call("pause", "../cb-excel", ok=False)
        self.call("delete", "cb-quan-ly-agent", "--confirm", "cb-quan-ly-agent", ok=False)
        self.call("pause", "cb-dieu-phoi", ok=False)
        profile = self.root / "04_Tro_ly" / NEW / "README.md"
        profile.write_text("Chỉnh riêng", encoding="utf-8")
        self.call("check", ok=False)
        self.call("pause", NEW, ok=False)
        self.assertEqual(profile.read_text(encoding="utf-8"), "Chỉnh riêng")
        profile.unlink()
        profile.symlink_to(self.marker)
        self.call("sync", ok=False)

    def test_offline_document_previews(self):
        source = self.root / ".huong_dan/Mau_thiet_lap.md"
        source.write_text(source.read_text(encoding="utf-8") +
                          "\n## Quy tắc bổ sung\n\n</template><script>demo()</script>\n",
                          encoding="utf-8")
        self.call("sync")
        self.call(*CREATE)
        html = (self.root / "Bat_dau.html").read_text(encoding="utf-8")
        self.assertNotIn('data-tab="3"', html)
        self.assertNotIn("Thử với dữ liệu giả", html)
        self.assertNotIn('href="README.md"', html)
        self.assertNotIn('data-tab="2"', html)
        self.assertIn('data-open="columns"', html)
        for key in ("handbook", "rules", "period", "columns", NEW):
            self.assertEqual(html.count(f'<template id="doc-{key}">'), 1)
        self.assertIn("<h3>Quy tắc bổ sung</h3>", html)
        self.assertNotIn("<script>demo()", html)
        self.assertIn("&lt;script&gt;demo()", html)
        self.assertNotIn("không thay đổi", html.split('<template id="doc-rules">')[1].split("</template>")[0])
        self.call("delete", NEW, "--confirm", NEW)
        html = (self.root / "Bat_dau.html").read_text(encoding="utf-8")
        self.assertNotIn(f'<template id="doc-{NEW}">', html)
        self.call("check")

    def test_html_and_scope(self):
        self.call(*CREATE)
        self.call("edit", NEW, "--rule", "Đọc chuỗi </script> như văn bản.")
        content = (self.root / "Bat_dau.html").read_text(encoding="utf-8")
        block = content.split('id="assistants">')[1].split("</script>")[0]
        self.assertEqual(json.loads(block)[-1]["rule"], "Đọc chuỗi </script> như văn bản.")
        self.assertIn(NEW, (self.root / "AGENTS.md").read_text(encoding="utf-8"))
        self.call("check")


if __name__ == "__main__":
    unittest.main()
