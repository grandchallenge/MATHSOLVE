#!/usr/bin/env python3
"""Fail-closed coverage reconciliation for the bounded three-plus-two replay."""
import argparse
from collections import Counter
import hashlib
from pathlib import Path

FIELDS = ("source", "forced", "banks", "quarticpass", "systempass", "radpass",
          "covers", "coverfail", "processed", "projected_assignments",
          "max_projected_dim", "assignments", "individual_radpass",
          "signaturepass", "signaturebanks")

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def pairs(line):
    tokens = line.split()
    assert len(tokens) % 2 == 0
    return {k: int(v) for k, v in zip(tokens[::2], tokens[1::2])}

def domain(path, profile):
    rows = {}
    summary = request = False
    for line in path.read_text().splitlines():
        if line.startswith("ORBIT "):
            _, i, j, *xs = line.split()
            assert j == "J" and len(xs) == 8 and int(i) not in rows
            rows[int(i)] = tuple(map(int, xs))
        elif line.startswith("request_profile "):
            assert not request and pairs(line)=={"request_profile":profile,"request_begin":-1,"request_end":-1}
            request = True
        elif line.startswith("profiles "):
            assert not summary
            summary = True
            d = pairs(line)
            assert d["profiles"] == 296 and d["label_profiles"] == 264
            assert d["orbitlabels"] == 45
    assert summary and request
    assert sorted(rows) == list(range(45)) and len(set(rows.values())) == 45
    for xs in rows.values():
        assert xs[0] == 0 and tuple(sorted(xs)) == xs and len(set(xs)) == 8
        assert all(a ^ b in xs for a in xs for b in xs)
    return rows

def result(path, profile, orbit):
    d = {}
    rad, free = {}, {}
    for line in path.read_text().splitlines():
        if line.startswith(("radical ", "freedim ")):
            t, dim, c, n = line.split()
            assert c == "count"
            table = rad if t == "radical" else free
            assert int(dim) not in table
            table[int(dim)] = int(n)
        else:
            row = pairs(line)
            assert not set(d) & set(row)
            d.update(row)
    assert set(d) == set(FIELDS) | {"profiles", "label_profiles", "orbitlabels", "request_profile", "request_begin", "request_end"}
    assert (d.pop("request_profile"),d.pop("request_begin"),d.pop("request_end")) == (profile,orbit,orbit+1)
    assert (d["profiles"], d["label_profiles"], d["orbitlabels"], d["processed"]) == (296,264,45,1)
    assert all(v >= 0 for v in d.values())
    assert d["banks"] >= d["quarticpass"] >= d["systempass"] >= d["radpass"] >= d["signaturebanks"]
    assert sum(rad.values()) == d["systempass"] and rad.get(0,0) == d["radpass"]
    assert sum(free.values()) == d["radpass"]
    assert sum((1 << k)*v for k,v in free.items()) == d["assignments"]
    assert d["projected_assignments"] <= d["assignments"]
    assert d["signaturepass"] <= d["individual_radpass"] <= d["assignments"]
    return d

def main():
    p = argparse.ArgumentParser()
    p.add_argument("root", type=Path, help="directory with domain2.txt..domain5.txt and shards/")
    p.add_argument("out", type=Path, help="output TSV; only created after exact coverage checks")
    a = p.parse_args()
    root, out = a.root, a.out
    keys = {(p,i) for p in range(2,6) for i in range(45)}
    expected = {f"{p}-{i}.txt" for p,i in keys}
    observed = {f.name for f in (root/"shards").glob("*.txt")}
    assert observed == expected, (sorted(expected-observed), sorted(observed-expected))
    ds = {p:domain(root/f"domain{p}.txt",p) for p in range(2,6)}
    assert all(ds[p] == ds[2] for p in range(2,6))
    rows = ["profile\torbit\tJ\t" + "\t".join(FIELDS) + "\tsha256"]
    totals = {p:Counter() for p in ds}
    for p,i in sorted(keys):
        f = root/"shards"/f"{p}-{i}.txt"
        d = result(f,p,i)
        for k in FIELDS:
            if k == "max_projected_dim":
                totals[p][k] = max(totals[p][k], d[k])
            else:
                totals[p][k] += d[k]
        rows.append("\t".join([str(p),str(i),",".join(map(str,ds[p][i]))]+[str(d[k]) for k in FIELDS]+[sha(f)]))
    assert all(totals[p]["processed"] == 45 for p in ds)
    tmp = out.with_name(out.name+".tmp")
    tmp.write_text("\n".join(rows)+"\n")
    tmp.replace(out)
    total = Counter()
    for p in sorted(totals):
        t = totals[p]
        print("PROFILE",p,*(f"{k}={t[k]}" for k in FIELDS))
        for k in FIELDS:
            if k == "max_projected_dim": total[k] = max(total[k],t[k])
            else: total[k] += t[k]
    print("TOTAL",*(f"{k}={total[k]}" for k in FIELDS))
    print("COVERAGE",len(keys),"/",len(expected))
    print("LEDGER_SHA256",sha(out))
    assert total["processed"] == 180
    assert total["signaturepass"] == total["signaturebanks"] == 0

if __name__ == "__main__":
    main()
