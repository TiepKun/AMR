"""Kiem tra thu muc RUN (vd runs/20261207_0243_A0_smoke) co du tep bat buoc.

Dung: python scripts/check_run.py <RUN_DIR>
Exit 0 neu PASS, 1 neu thieu tep. Chi kiem su ton tai/cau truc, khong kiem noi dung khoa hoc.
"""
import json
import os
import re
import sys

RUN_FILES = ["00_machine.txt", "01_repo.txt", "02_data_sha.txt", "04_env.txt", "05_split_counts.json"]
TRY_FILES = ["command.txt", "versions.txt", "stdout.log", "exit_code.txt", "metrics_epoch.jsonl", "RESULT.txt"]


def _nonempty(p):
    return os.path.isfile(p) and os.path.getsize(p) > 0


def try_passed(tdir):
    """Try 'dat' = RESULT.txt co dong cuoi 'TONG: PASS'."""
    p = os.path.join(tdir, "RESULT.txt")
    if not os.path.isfile(p):
        return False
    lines = [ln.strip() for ln in open(p, encoding="utf-8").read().splitlines() if ln.strip()]
    return bool(lines) and lines[-1] == "TONG: PASS"


def check_try(tdir):
    errs = []
    for f in TRY_FILES:
        if not _nonempty(os.path.join(tdir, f)):
            errs.append(f"{os.path.basename(tdir)}/{f}: thieu hoac rong")
    ck = os.path.join(tdir, "ckpt")
    cks = [x for x in os.listdir(ck) if x.endswith(".ckpt")] if os.path.isdir(ck) else []
    if len(cks) != 1:
        errs.append(f"{os.path.basename(tdir)}/ckpt: can dung 1 .ckpt, co {len(cks)}")
    return errs


def check_run(run):
    errs = []
    if not os.path.isdir(run):
        return [f"{run}: khong phai thu muc"], None
    for f in RUN_FILES:
        if not _nonempty(os.path.join(run, f)):
            errs.append(f"{f}: thieu hoac rong")
    sp = os.path.join(run, "05_split_counts.json")
    if _nonempty(sp):
        try:
            json.load(open(sp, encoding="utf-8"))
        except ValueError as e:
            errs.append(f"05_split_counts.json: JSON loi ({e})")
    tries = sorted(d for d in os.listdir(run) if re.fullmatch(r"try_\d+", d) and os.path.isdir(os.path.join(run, d)))
    good = [d for d in tries if try_passed(os.path.join(run, d))]
    if not good:
        errs.append(f"khong co try nao dat (RESULT.txt 'TONG: PASS'); cac try: {tries}")
        return errs, None
    chosen = good[-1]
    errs += check_try(os.path.join(run, chosen))
    return errs, chosen


def main(argv):
    if len(argv) != 2:
        print(__doc__)
        return 2
    errs, chosen = check_run(argv[1])
    if errs:
        print("FAIL")
        for e in errs:
            print(" -", e)
        return 1
    print(f"PASS (try dat: {chosen})")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
