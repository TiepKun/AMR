"""Test nho cho scripts/check_run.py; dung tmp_path, khong phu thuoc RUN that."""
import importlib.util
import json
import os

_spec = importlib.util.spec_from_file_location(
    "check_run", os.path.join(os.path.dirname(__file__), "..", "scripts", "check_run.py")
)
check_run = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(check_run)


def _w(p, text="x"):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text)


def make_run(root, result="a\nTONG: PASS\n", n_ckpt=1):
    for f in check_run.RUN_FILES:
        _w(root / f, json.dumps({"ok": 1}) if f.endswith(".json") else "x")
    t = root / "try_01"
    for f in check_run.TRY_FILES:
        _w(t / f, result if f == "RESULT.txt" else "x")
    for i in range(n_ckpt):
        _w(t / "ckpt" / f"m{i}.ckpt")
    return root


def test_run_day_du_pass(tmp_path):
    errs, chosen = check_run.check_run(str(make_run(tmp_path)))
    assert errs == [] and chosen == "try_01"
    assert check_run.main(["check_run.py", str(tmp_path)]) == 0


def test_thieu_file_run_fail(tmp_path):
    make_run(tmp_path)
    (tmp_path / "04_env.txt").unlink()
    errs, _ = check_run.check_run(str(tmp_path))
    assert any("04_env.txt" in e for e in errs)
    assert check_run.main(["check_run.py", str(tmp_path)]) == 1


def test_thieu_file_try_fail(tmp_path):
    make_run(tmp_path)
    (tmp_path / "try_01" / "stdout.log").unlink()
    errs, _ = check_run.check_run(str(tmp_path))
    assert any("stdout.log" in e for e in errs)


def test_ckpt_phai_dung_mot(tmp_path):
    for n in (0, 2):
        d = tmp_path / f"r{n}"
        errs, _ = check_run.check_run(str(make_run(d, n_ckpt=n)))
        assert any(".ckpt" in e for e in errs)


def test_try_khong_dat_fail(tmp_path):
    make_run(tmp_path, result="a\nTONG: FAIL\n")
    errs, chosen = check_run.check_run(str(tmp_path))
    assert chosen is None and errs


def test_json_hong_fail(tmp_path):
    make_run(tmp_path)
    (tmp_path / "05_split_counts.json").write_text("{khong phai json")
    errs, _ = check_run.check_run(str(tmp_path))
    assert any("JSON" in e for e in errs)
