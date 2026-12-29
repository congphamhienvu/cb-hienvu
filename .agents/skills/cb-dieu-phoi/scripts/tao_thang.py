"""Tạo các thư mục tháng trống cho C&B. Dùng Python 3, không cần gói ngoài."""
import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]


def tao_thang(ky, bhxh=False, chi_bhxh=False):
    if not re.fullmatch(r"[1-9][0-9]{3}-(?:0[1-9]|1[012])", ky):
        raise ValueError("Dùng định dạng YYYY-MM, ví dụ 2027-01.")
    folders = []
    if not chi_bhxh:
        folders.extend(Path("03_Cong_Luong", ky, name)
                       for name in ("01_Cham_cong", "02_Tinh_luong"))
    if bhxh or chi_bhxh:
        folders.append(Path("02_BHXH", ky))
    for rel in folders:
        p = ROOT
        for part in rel.parts:
            p = p / part
            if p.is_symlink() or (p.exists() and not p.is_dir()):
                raise ValueError(f"Không tạo được vì có tệp hoặc liên kết tại {p.relative_to(ROOT)}.")
    for rel in folders:
        p = ROOT / rel
        if p.is_dir():
            print("Đã có, giữ nguyên", rel)
        else:
            p.mkdir(parents=True, exist_ok=True)
            print("Đã tạo", rel)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ky", help="YYYY-MM")
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--bhxh", action="store_true", help="Tạo thêm thư mục BHXH")
    modes.add_argument("--chi-bhxh", action="store_true", help="Chỉ tạo thư mục BHXH")
    args = parser.parse_args()
    try:
        tao_thang(args.ky, args.bhxh, args.chi_bhxh)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
