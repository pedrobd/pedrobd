"""Procura o preço de artigos novos no Continente e no Pingo Doce.

Uso: python3 novo.py entrada.json saida.json
entrada: [{"id": "...", "n": "Croissant brioche", "q": "2 embalagens"}, ...]
saida:   {"<id>": {"c": 2.49, "p": 2.29, "q": "2 embalagens", "usados": {...}} | {"nao": true}}
Custo = mediana dos 3 mais baratos entre os 10 primeiros resultados que contêm
todas as palavras do nome, para a quantidade pedida (kg/L pelo preço unitário,
caso contrário número de embalagens, 1 por omissão).
"""
import json, re, sys, os, statistics, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scrape import cont, pingo, unit

STOP = {"de", "do", "da", "dos", "das", "com", "sem", "e", "o", "a", "os", "as", "para", "em", "ou"}
def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    return re.sub(r"[^a-z0-9 ]", " ", "".join(c for c in s if unicodedata.category(c) != "Mn"))
def stem(w): return re.sub(r"(oes|aes|es|s)$", "", w)
def words(s): return [stem(w) for w in norm(s).split() if w not in STOP and len(w) > 1]

def medida(q):
    t = norm(q or "").replace(" ", " ")
    m = re.search(r"(\d+(?:[.,]\d+)?)\s*(kg|quilo|g|grama|l|litro|ml)\b", (q or "").lower().replace(",", "."))
    if m:
        v = float(m.group(1)); u = m.group(2)
        if u in ("g", "grama"): return ("kg", v / 1000)
        if u in ("kg", "quilo"): return ("kg", v)
        if u == "ml": return ("L", v / 1000)
        return ("L", v)
    m = re.search(r"\d+", t)
    return ("un", int(m.group(0)) if m else 1)

def custo(rows, nome, q):
    ws = words(nome); kind, amt = medida(q); cs = []; usados = []
    for r in rows:
        nw = set(stem(w) for w in norm(r["n"]).split())
        if not all(any(x.startswith(w) or w.startswith(x) for x in nw) for w in ws): continue
        if kind == "un": c = r["p"] * amt
        else:
            u = unit(r)
            if kind not in u: continue
            c = u[kind] * amt
        cs.append(c); usados.append([r["n"], r["size"], r["p"]])
        if len(cs) >= 10: break
    if not cs: return None, []
    best = sorted(zip(cs, usados))[:3]
    return round(statistics.median([b[0] for b in best]), 2), [b[1] for b in best]

def main(inp, out):
    itens = json.load(open(inp, encoding="utf8")); res = {}
    for it in itens:
        c, uc = custo(cont(it["n"]), it["n"], it.get("q"))
        p, up = custo(pingo(it["n"]), it["n"], it.get("q"))
        res[it["id"]] = {"nao": True} if c is None and p is None else {"c": c if c is not None else p, "p": p if p is not None else c, "q": it.get("q", ""), "usados": {"continente": uc, "pingodoce": up}}
        print(it["n"], res[it["id"]].get("c"), res[it["id"]].get("p"), flush=True)
    json.dump(res, open(out, "w", encoding="utf8"), ensure_ascii=False, indent=1)

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
