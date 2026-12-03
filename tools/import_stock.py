#!/usr/bin/env python3
"""Converte a folha de contagem de stock (xlsx) em data/loja-alto-mae.json.
Uso: python3 tools/import_stock.py caminho/da/folha.xlsx
Depois: python3 build.py"""
import sys, re, json, os, openpyxl

CATS = [  # (id, palavras)
 ("shakers", ["shaker"]),
 ("queima", ["carnicut", "cla ", "fat loss", "phedra", "lipo", "keto burner"]),
 ("proteina", ["whey", "diet protein", "isopro", "plant pro"]),
 ("massa", ["hyperbolic mass", "super grow"]),
 ("creatina", ["creatine"]),
 ("aminoacidos", ["bcaa", "glutamine", "aminos", "amino", "beta alanine", "all 9"]),
 ("pretreino", ["hyperdrive", "pump", "qhush"]),
]
FIX = {"Hardacore": "Hardcore", "Pinneaple": "Pineapple"}

def price(p):
    if p is None: return None
    if isinstance(p, (int, float)): return int(p)
    m = re.search(r"\d+", str(p).replace(" ", ""))
    return int(m.group()) if m else None

def cat(name):
    n = name.lower() + " "
    for cid, words in CATS:
        if any(w in n for w in words): return cid
    return "saude"

def main(src):
    ws = openpyxl.load_workbook(src).active
    out = []
    for r in ws.iter_rows(min_row=3, values_only=True):
        if not r[1]: continue
        name = re.sub(r"^\d+[a-z]?\s+", "", r[1].strip())
        name = re.sub(r"\s+", " ", name)
        for a, b in FIX.items(): name = name.replace(a, b)
        qty = r[3] if isinstance(r[3], (int, float)) else None
        out.append({"name": name, "cat": cat(name), "price": price(r[2]), "qty": None if qty is None else int(qty)})
    dst = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "loja-alto-mae.json")
    json.dump(out, open(dst, "w"), ensure_ascii=False, indent=1)
    print(len(out), "produtos ->", os.path.normpath(dst))

if __name__ == "__main__":
    main(sys.argv[1])
