"""Kiem tra du lieu truoc khi train A0 smoke (T03, plan_T02 muc 'Phep kiem truoc train').

Chay tu ROOT (duong dan tuong doi, ROOT co dau cach):
    .venvs/amrgnn-b6b599c/bin/python runs/20261207_0243_A0_smoke/check_splits.py

Ghi RUN/05_split_counts.json va RUN/05_split_counts.txt. Exit 0 neu moi phep kiem PASS, 1 neu co FAIL.
ID luon doc bang dtype=str. Phan so sanh voi cach doc cua tac gia (read_csv khong dtype -> astype(str))
chi de dem so ID bi bien dang (vd '1352.10' -> '1352.1').
"""
import json
import os
import sys

import pandas as pd

RUN = os.path.dirname(os.path.abspath(__file__))
D = "data/raw/data"
ANTI = "vancomycin"
EXPECT = {
    "train": (804, 864),
    "val": (201, 217),
    "predict": (251, 271),
}
WHOLE_N = 2608

checks = []  # (name, ok, detail)


def chk(name, ok, detail=""):
    checks.append((name, bool(ok), str(detail)))


def read_ids_str(path):
    return pd.read_csv(path, header=None, names=["id"], dtype=str)["id"].tolist()


def read_ids_author(path):
    # dung nhu src/utils.py: khong dtype, roi astype(str)
    return pd.read_csv(path, header=None, names=["id"])["id"].astype(str).tolist()


def main():
    out = {"antimicrobial": ANTI, "expected": {k: list(v) for k, v in EXPECT.items()}}
    ids = {k: read_ids_str(f"{D}/{k}.ids") for k in ["whole", "train", "val", "predict"]}
    out["n_ids"] = {k: len(v) for k, v in ids.items()}
    out["n_unique_ids"] = {k: len(set(v)) for k, v in ids.items()}
    chk("whole.ids 2608 dong", len(ids["whole"]) == WHOLE_N, len(ids["whole"]))
    chk("ID khong trung trong tung tap", all(len(set(v)) == len(v) for v in ids.values()))

    lab = pd.read_csv(f"{D}/ast_labels.csv", dtype={"id": str})
    lab_raw_cols = list(lab.columns)
    out["labels_columns"] = lab_raw_cols
    chk("ast_labels co cot id va vancomycin", "id" in lab.columns and ANTI in lab.columns, lab_raw_cols)
    chk("ast_labels id duy nhat", lab["id"].is_unique, f"{lab['id'].nunique()}/{len(lab)}")
    lab_idx = lab.drop_duplicates("id").set_index("id")[ANTI]

    wset = set(ids["whole"])
    missing_in_labels = sorted(wset - set(lab_idx.index))
    chk("whole subset labels", not missing_in_labels, f"thieu {len(missing_in_labels)}: {missing_in_labels[:5]}")
    ylab = lab_idx.reindex(ids["whole"])
    nan_n = int(ylab.isna().sum())
    vals = sorted(set(ylab.dropna().astype(int).tolist()))
    chk("nhan vancomycin khong rong tren whole", nan_n == 0, f"rong={nan_n}")
    chk("nhan chi {0,1}", vals == [0, 1], vals)

    tr, va, pr = set(ids["train"]), set(ids["val"]), set(ids["predict"])
    chk("train/val/predict doi mot khong giao", not (tr & va) and not (tr & pr) and not (va & pr),
        f"tv={len(tr & va)} tp={len(tr & pr)} vp={len(va & pr)}")
    chk("hop 3 tap == whole", (tr | va | pr) == wset, f"hop={len(tr | va | pr)} whole={len(wset)}")

    counts = {}
    for k in ["train", "val", "predict"]:
        y = lab_idx.reindex(ids[k])
        s = int((y == 0).sum())
        r = int((y == 1).sum())
        counts[k] = {"S": s, "R": r, "n": len(ids[k])}
        exp = EXPECT[k]
        chk(f"{k} S/R == {exp[0]}/{exp[1]}", (s, r) == exp, f"thuc te S={s} R={r} (lech S {s-exp[0]:+d}, R {r-exp[1]:+d})")
    ws = int((ylab == 0).sum())
    wr = int((ylab == 1).sum())
    counts["whole"] = {"S": ws, "R": wr, "n": len(ids["whole"])}
    out["counts"] = counts

    # so sanh cach doc cua tac gia
    cmp = {}
    all_ok = True
    for k in ["whole", "train", "val", "predict"]:
        a = read_ids_author(f"{D}/{k}.ids")
        s = ids[k]
        diff = [(x, y) for x, y in zip(s, a) if x != y]
        cmp[k] = {"n_diff": len(diff), "examples_str_vs_author": diff[:5], "author_unique": len(set(a)), "str_unique": len(set(s))}
        if diff or len(set(a)) != len(set(s)):
            all_ok = False
    # nhan: cot id cua ast_labels cung bi doc theo cach tac gia
    a_lab = pd.read_csv(f"{D}/ast_labels.csv")["id"].astype(str).tolist()
    s_lab = lab["id"].tolist()
    dl = [(x, y) for x, y in zip(s_lab, a_lab) if x != y]
    cmp["labels_id"] = {"n_diff": len(dl), "examples_str_vs_author": dl[:5], "dtype_author": str(pd.read_csv(f"{D}/ast_labels.csv")["id"].dtype)}
    if dl:
        all_ok = False
    out["author_read_vs_dtype_str"] = cmp
    chk("cach doc tac gia == dtype=str (so ID khac = 0)", all_ok, {k: v["n_diff"] for k, v in cmp.items()})

    # ma tran ke
    m1 = pd.read_csv(f"{D}/fcgr_adj_matrix.csv", index_col=0, dtype=str, nrows=0)  # chi lay cot
    cols1 = list(m1.columns)
    m2 = pd.read_csv(f"{D}/snps_adj_matrix.csv", index_col=0, dtype=str, nrows=0)
    cols2 = list(m2.columns)
    a1 = pd.read_csv(f"{D}/fcgr_adj_matrix.csv", index_col=0)
    a2 = pd.read_csv(f"{D}/snps_adj_matrix.csv", index_col=0)
    out["adj"] = {"fcgr_shape": list(a1.shape), "snps_shape": list(a2.shape), "n_cols_str": len(cols1)}
    chk("cot hai ma tran ke giong het (str, thu tu)", cols1 == cols2, f"{len(cols1)} vs {len(cols2)}")
    idx_str = pd.read_csv(f"{D}/fcgr_adj_matrix.csv", usecols=[0], dtype=str).iloc[:, 0].tolist()
    chk("index == cot (fcgr, str)", idx_str == cols1, f"{len(idx_str)} vs {len(cols1)}")
    chk("ma tran ke vuong", a1.shape[0] == a1.shape[1] and a2.shape[0] == a2.shape[1], f"{a1.shape} {a2.shape}")
    ok_sym = True
    ok_diag = True
    ne = {}
    vals_adj = {}
    for nm, a in [("fcgr", a1), ("snps", a2)]:
        v = a.to_numpy()
        ok_sym &= bool((v == v.T).all())
        ok_diag &= bool((v.diagonal() == 0).all())
        ne[nm] = {"nnz_directed": int((v != 0).sum()), "edges_undirected": int((v != 0).sum() // 2)}
        vals_adj[nm] = sorted({int(x) for x in set(v.ravel().tolist())})[:5]
    out["adj"].update(ne)
    out["adj"]["unique_values_head"] = vals_adj
    chk("ma tran ke doi xung", ok_sym)
    chk("duong cheo = 0", ok_diag)
    in_whole = [c for c in cols1 if c in wset]
    out["adj"]["cols_in_whole"] = len(in_whole)
    out["adj"]["cols_not_in_whole"] = len(cols1) - len(in_whole)
    chk("whole subset cot ma tran ke (str)", wset <= set(cols1), f"thieu {len(wset - set(cols1))}")
    chk("so cot ma tran ke thuoc whole == 2608", len(in_whole) == WHOLE_N, len(in_whole))

    # .pt
    import torch

    lens, bad_val, missing_pt = set(), 0, []
    for i in ids["whole"]:
        fp = f"{D}/extracted_unitigs/{i}.pt"
        if not os.path.exists(fp):
            missing_pt.append(i)
            continue
        t = torch.load(fp)
        lens.add(int(t.numel()))
        u = set(torch.unique(t).tolist())
        if not u <= {0, 1, 0.0, 1.0}:
            bad_val += 1
    out["pt"] = {"missing": len(missing_pt), "lengths": sorted(lens), "files_with_non01": bad_val,
                 "n_files_dir": len([f for f in os.listdir(f"{D}/extracted_unitigs") if f.endswith('.pt')])}
    chk("du 2608 .pt cho whole", not missing_pt, f"thieu {len(missing_pt)}: {missing_pt[:5]}")
    chk(".pt cung do dai", len(lens) == 1, sorted(lens))
    chk(".pt chi gom {0,1}", bad_val == 0, f"{bad_val} file")

    out["checks"] = [{"name": n, "pass": ok, "detail": d} for n, ok, d in checks]
    out["all_pass"] = all(ok for _, ok, _ in checks)
    with open(os.path.join(RUN, "05_split_counts.json"), "w") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)
    lines = [f"# 05 split counts ({ANTI}); ID doc bang dtype=str"]
    for k in ["train", "val", "predict", "whole"]:
        c = counts[k]
        e = EXPECT.get(k)
        lines.append(f"{k:8s} n={c['n']:5d} S={c['S']:5d} R={c['R']:5d}" + (f"  ky vong S={e[0]} R={e[1]}" if e else ""))
    lines.append("")
    for n, ok, d in checks:
        lines.append(f"[{'PASS' if ok else 'FAIL'}] {n}  -- {d}")
    lines.append("")
    lines.append("TONG: " + ("PASS" if out["all_pass"] else "FAIL"))
    with open(os.path.join(RUN, "05_split_counts.txt"), "w") as f:
        f.write("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 0 if out["all_pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
