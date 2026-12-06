"""Wrapper A0 SMOKE TEST cho AMR-GNN (external/amr-gnn @ b6b599c). Day KHONG phai tai lap ket qua.

Khong sua ma tac gia: monkeypatch trong process.
  - bao utils.create_graph_dataset -> ghi dataset_stats.json
  - thay lightning.Trainer bang subclass them callback ghi metrics_epoch.jsonl, fit_end.json
  - runpy external/amr-gnn/src/train.py voi cac override Hydra.

Cach dung (cwd = ROOT, duong dan TUONG DOI vi ROOT co dau cach):
  python run_smoke.py train <TRY_DIR> [override hydra ...]
  python run_smoke.py finalize <TRY_DIR>      # sau khi train xong: ghi warnings.txt, RESULT.txt
"""
import json
import math
import os
import re
import runpy
import subprocess
import sys
import time

REPO = "external/amr-gnn"
EXPECT_MASK = {"train": (1668, 804, 864), "val": (418, 201, 217), "predict": (522, 251, 271)}
FORBID = re.compile(r"label|missing|index|mask|\bnan\b", re.I)
MAX_EPOCHS = 3


def _jdump(path, obj):
    with open(path, "w") as f:
        json.dump(obj, f, indent=2, ensure_ascii=False)


def _f(v):
    try:
        return float(v)
    except Exception:
        return float("nan")


def do_train(tdir, overrides):
    os.makedirs(tdir, exist_ok=True)
    sys.dont_write_bytecode = True
    sys.path.insert(0, os.path.abspath(os.path.join(REPO, "src")))
    t0 = time.time()
    print("== A0 SMOKE TEST (3 epoch, CPU) - khong phai tai lap; wrapper monkeypatch, khong sua ma tac gia ==", flush=True)

    import lightning as L
    import torch
    import utils  # external/amr-gnn/src/utils.py

    orig_create = utils.create_graph_dataset

    def patched_create(cfg):
        data, a1, a2 = orig_create(cfg)
        y = data.y.view(-1)
        st = {
            "n_nodes": int(data.x.size(0)),
            "x_shape": list(data.x.shape),
            "x_dtype": str(data.x.dtype),
            "y_shape": list(data.y.shape),
            "n_edges_directed_1(fcgr)": int(data.edge_index_1.size(1)),
            "n_edges_directed_2(snps)": int(data.edge_index_2.size(1)),
            "adj_nnz_1": int((a1.to_numpy() != 0).sum()),
            "adj_nnz_2": int((a2.to_numpy() != 0).sum()),
            "masks": {},
            "isolate_codes_equal_adj1_columns": [str(c) for c in a1.columns] == [str(c) for c in list(data.isolate_codes)],
            "adj1_columns_equal_adj2_columns": list(a1.columns) == list(a2.columns),
            # index cua ma tran ke duoc pandas doc thanh float64 (index_col=0) -> so sanh qua str(); phai khop cot tung dong
            "adj1_index_dtype": str(a1.index.dtype),
            "adj1_index_equal_adj2_index": list(a1.index) == list(a2.index),
            "adj1_index_str_equal_columns": [str(c) for c in a1.index] == [str(c) for c in a1.columns],
            "n_unique_isolate_codes": int(len(set(map(str, data.isolate_codes)))),
        }
        for name in ("train", "val", "test", "predict"):
            m = getattr(data, f"{name}_mask", None)
            if m is None:
                st["masks"][name] = None
                continue
            st["masks"][name] = {
                "n": int(m.sum()),
                "S": int((y[m] == 0).sum()),
                "R": int((y[m] == 1).sum()),
            }
        n0, n1 = int(y.eq(0).sum()), int(y.eq(1).sum())
        st["y_counts_all"] = {"S": n0, "R": n1}
        st["class_weight_formula"] = "y.eq(0).sum / y.eq(1).sum (src/train.py)"
        st["class_weight"] = [n0 / n1]
        overlap = {}
        mk = {k: getattr(data, f"{k}_mask") for k in ("train", "val", "predict") if getattr(data, f"{k}_mask", None) is not None}
        for a in mk:
            for b in mk:
                if a < b:
                    overlap[f"{a}&{b}"] = int((mk[a] & mk[b]).sum())
        st["mask_overlap"] = overlap
        _jdump(os.path.join(tdir, "dataset_stats.json"), st)
        return data, a1, a2

    utils.create_graph_dataset = patched_create

    class Recorder(L.Callback):
        def __init__(self):
            self.t_epoch = None
            self.rows = []

        def on_train_epoch_start(self, trainer, pl_module):
            self.t_epoch = time.time()

        def on_train_epoch_end(self, trainer, pl_module):
            cm = trainer.callback_metrics
            row = {
                "epoch": int(trainer.current_epoch),
                "train_loss": _f(cm["train_loss"]) if "train_loss" in cm else float("nan"),
                "train_auroc": _f(cm["train_auroc"]) if "train_auroc" in cm else float("nan"),
                "val_loss": _f(cm["val_loss"]) if "val_loss" in cm else float("nan"),
                "val_auroc": _f(cm["val_auroc"]) if "val_auroc" in cm else float("nan"),
                "lr": _f(trainer.optimizers[0].param_groups[0]["lr"]),
                "epoch_seconds": round(time.time() - (self.t_epoch or time.time()), 3),
            }
            self.rows.append(row)
            with open(os.path.join(tdir, "metrics_epoch.jsonl"), "a") as f:
                f.write(json.dumps(row) + "\n")

        def on_fit_end(self, trainer, pl_module):
            ck = [c for c in trainer.callbacks if c.__class__.__name__ == "ModelCheckpoint"]
            _jdump(
                os.path.join(tdir, "fit_end.json"),
                {
                    "current_epoch": int(trainer.current_epoch),
                    "global_step": int(trainer.global_step),
                    "max_epochs": trainer.max_epochs,
                    "should_stop": bool(trainer.should_stop),
                    "best_model_path": ck[0].best_model_path if ck else None,
                    "best_model_score": _f(ck[0].best_model_score) if ck and ck[0].best_model_score is not None else None,
                    "accelerator": trainer.accelerator.__class__.__name__,
                    "num_devices": trainer.num_devices,
                },
            )

    BaseTrainer = L.Trainer

    class SmokeTrainer(BaseTrainer):
        def __init__(self, *a, **kw):
            cbs = list(kw.get("callbacks") or [])
            cbs.append(Recorder())
            kw["callbacks"] = cbs
            super().__init__(*a, **kw)

    L.Trainer = SmokeTrainer

    mpath = os.path.join(tdir, "metrics_epoch.jsonl")
    if os.path.exists(mpath):
        os.remove(mpath)  # chi file do wrapper tao trong try_NN moi cua chinh no

    sys.argv = ["train.py", *overrides]
    print("overrides:", overrides, flush=True)
    try:
        runpy.run_path(os.path.join(REPO, "src", "train.py"), run_name="__main__")
    finally:
        _jdump(os.path.join(tdir, "wall_time.json"), {"wall_seconds": round(time.time() - t0, 2), "torch": torch.__version__})
    return 0


def do_finalize(tdir):
    res = []  # (name, ok, detail)

    def chk(name, ok, detail=""):
        res.append((name, bool(ok), str(detail)))

    def rd(name):
        p = os.path.join(tdir, name)
        return open(p).read() if os.path.exists(p) else None

    # warnings.txt tu stdout.log
    log = rd("stdout.log") or ""
    log = log.replace("\r", "\n")
    wl = [ln for ln in log.splitlines() if re.search(r"warn", ln, re.I)]
    with open(os.path.join(tdir, "warnings.txt"), "w") as f:
        f.write("\n".join(wl) + ("\n" if wl else ""))
    bad = [ln for ln in wl if FORBID.search(ln)]
    # cung quet toan bo log cho cac thong bao loi du lieu dac trung
    bad_all = [ln for ln in log.splitlines() if re.search(r"Missing label|Different (columns|index)|Invalid distance|Traceback", ln)]

    ec = (rd("exit_code.txt") or "").strip()
    chk("exit code == 0", ec == "0", f"exit_code={ec!r}")

    rows = []
    mp = os.path.join(tdir, "metrics_epoch.jsonl")
    if os.path.exists(mp):
        rows = [json.loads(x) for x in open(mp) if x.strip()]
    ok_rows = len(rows) == MAX_EPOCHS and [r["epoch"] for r in rows] == list(range(MAX_EPOCHS))
    chk("metrics_epoch.jsonl: dung 3 dong epoch 0,1,2", ok_rows, f"{len(rows)} dong")
    fin = all(all(math.isfinite(r[k]) for k in ("train_loss", "train_auroc", "val_loss", "val_auroc")) for r in rows) if rows else False
    chk("train/val loss va auroc huu han (khong NaN/thieu)", fin, "")
    chk("train_loss > 0 va val_loss > 0", bool(rows) and all(r["train_loss"] > 0 and r["val_loss"] > 0 for r in rows), "")

    fe = {}
    if os.path.exists(os.path.join(tdir, "fit_end.json")):
        fe = json.load(open(os.path.join(tdir, "fit_end.json")))
    chk("fit_end.json: current_epoch == 3", fe.get("current_epoch") == MAX_EPOCHS, fe.get("current_epoch"))

    ckd = os.path.join(tdir, "ckpt")
    cks = [x for x in os.listdir(ckd) if x.endswith(".ckpt")] if os.path.isdir(ckd) else []
    ck_ok = False
    ck_detail = f"{len(cks)} file"
    if len(cks) == 1:
        try:
            import torch

            c = torch.load(os.path.join(ckd, cks[0]), map_location="cpu", weights_only=False)
            ck_ok = "state_dict" in c
            ck_detail = f"{cks[0]} epoch={c.get('epoch')} global_step={c.get('global_step')} n_state={len(c.get('state_dict', {}))}"
        except Exception as e:  # noqa: BLE001
            ck_detail = f"{cks[0]} khong doc duoc: {e!r}"
    chk("dung 1 .ckpt va doc duoc", ck_ok, ck_detail)

    ds = {}
    if os.path.exists(os.path.join(tdir, "dataset_stats.json")):
        ds = json.load(open(os.path.join(tdir, "dataset_stats.json")))
    mk = ds.get("masks", {})
    ok_mask = bool(mk)
    det = []
    for k, (n, s, r) in EXPECT_MASK.items():
        m = mk.get(k) or {}
        got = (m.get("n"), m.get("S"), m.get("R"))
        det.append(f"{k}={got}")
        ok_mask &= got == (n, s, r)
    chk("mask tong 1668/418/522 va S/R khop ky vong", ok_mask, "; ".join(det))
    chk("n_nodes == 2608, x.shape == [2608, 862]", ds.get("n_nodes") == 2608 and ds.get("x_shape") == [2608, 862], ds.get("x_shape"))
    chk("isolate_codes trung thu tu cot ma tran ke (va 2 ma tran cung cot/index)",
        ds.get("isolate_codes_equal_adj1_columns") and ds.get("adj1_columns_equal_adj2_columns")
        and ds.get("adj1_index_equal_adj2_index") and ds.get("adj1_index_str_equal_columns"),
        {k: ds.get(k) for k in ("isolate_codes_equal_adj1_columns", "adj1_columns_equal_adj2_columns", "adj1_index_equal_adj2_index", "adj1_index_str_equal_columns", "adj1_index_dtype")})
    chk("mask doi mot khong giao", bool(ds) and all(v == 0 for v in ds.get("mask_overlap", {"x": 1}).values()), ds.get("mask_overlap"))
    chk("warnings.txt khong co label/missing/index/mask/NaN; log khong co loi du lieu", not bad and not bad_all,
        f"{len(wl)} dong warning; khop cam: {bad[:3]} {bad_all[:3]}")

    g = subprocess.run(["git", "-C", REPO, "status", "--short"], capture_output=True, text=True)
    chk("REPO external/amr-gnn git status sach", g.returncode == 0 and g.stdout.strip() == "", g.stdout.strip()[:200] or "sach")

    wall = {}
    if os.path.exists(os.path.join(tdir, "wall_time.json")):
        wall = json.load(open(os.path.join(tdir, "wall_time.json")))

    allp = all(ok for _, ok, _ in res)
    L = ["A0 SMOKE TEST - AMR-GNN (external/amr-gnn @ b6b599c), E. faecium - vancomycin, 3 epoch, CPU (Mac M4)",
         "Day la smoke test (chay thong pipeline), KHONG phai tai lap ket qua; 3 epoch khong the so voi 200 epoch cua tac gia.",
         "Wrapper monkeypatch trong process (Trainer + create_graph_dataset), khong sua ma tac gia; seed khong dam bao bit-exact.",
         f"try dir: {tdir}", ""]
    for n, ok, d in res:
        L.append(f"[{'PASS' if ok else 'FAIL'}] {n}  -- {d}")
    L += ["", "Bang loss/AUROC theo epoch:", "epoch | train_loss | val_loss | train_auroc | val_auroc | lr | epoch_s"]
    for r in rows:
        L.append(f"{r['epoch']:5d} | {r['train_loss']:.6f} | {r['val_loss']:.6f} | {r['train_auroc']:.4f} | {r['val_auroc']:.4f} | {r['lr']:g} | {r['epoch_seconds']}")
    if ds:
        L += ["", f"class_weight (S/R) = {ds.get('class_weight')}; edges fcgr={ds.get('n_edges_directed_1(fcgr)')} snps={ds.get('n_edges_directed_2(snps)')} (directed COO)"]
    L += ["", f"Thoi gian tong (wrapper): {wall.get('wall_seconds')} s; torch {wall.get('torch')}",
          "", "TONG: " + ("PASS" if allp else "FAIL")]
    with open(os.path.join(tdir, "RESULT.txt"), "w") as f:
        f.write("\n".join(L) + "\n")
    print("\n".join(L))
    return 0 if allp else 1


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "train":
        sys.exit(do_train(sys.argv[2], sys.argv[3:]))
    elif mode == "finalize":
        sys.exit(do_finalize(sys.argv[2]))
    else:
        sys.exit("mode: train|finalize")
