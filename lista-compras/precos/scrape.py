import re,json,html,sys,subprocess,statistics,concurrent.futures as cf,urllib.parse
sys.path.insert(0,''+__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'')
from spec import S
UA="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36"
def get(u):
    r=subprocess.run(["curl","-sL","--max-time","40","-A",UA,u],capture_output=True)
    return r.stdout.decode("utf8","replace")
def num(s):
    try: return float(s.replace(".","").replace(",",".")) if "," in s else float(s)
    except ValueError: return None
def cont(q):
    s=get("https://www.continente.pt/pesquisa/?q="+urllib.parse.quote(q)+"&start=0&sz=24")
    out=[]
    parts=s.split("data-product-tile-impression=")[1:]
    for p in parts:
        j=html.unescape(p[1:p.find("'",1)])
        try: d=json.loads(j)
        except: continue
        seg=p[:9000]
        qm=re.search(r'class="pwc-tile--quantity[^"]*"[^>]*>([^<]*)<',seg)
        sm=re.search(r'class="pwc-tile--price-secondary[^"]*"[^>]*>(.*?)</',seg,re.S)
        sec=re.sub(r'<[^>]+>|\s','',html.unescape(sm.group(1))) if sm else ""
        um=re.search(r'([\d.,]+)€/(kg|lt|l|un|dz|mt|m)',sec,re.I)
        out.append(dict(n=html.unescape(d["name"]),p=float(d["price"]),size=html.unescape(qm.group(1).strip()) if qm else "",
          per=num(um.group(1)) if um else None,pu=(um.group(2).lower() if um else "")))
    return out
def pingo(q):
    s=get("https://www.pingodoce.pt/on/demandware.store/Sites-pingo-doce-Site/default/Search-Show?q="+urllib.parse.quote(q))
    out=[]
    for p in s.split('class="product-tile-pd"')[1:]:
        m=re.search(r"data-gtm-info='([^']*)'",p[:3000])
        if not m: continue
        try: d=json.loads(html.unescape(m.group(1)))["items"][0]
        except: continue
        um=re.search(r'class="product-unit"[^>]*>(.*?)</',p,re.S)
        u=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',um.group(1)))).strip() if um else ""
        pm=re.search(r'\|\s*([\d.,]+)\s*€\s*/\s*(\w+)',u)
        out.append(dict(st="p",n=html.unescape(d["item_name"]),p=float(d["price"]),size=u.split("|")[0].strip(),
          per=num(pm.group(1)) if pm else None,pu=(pm.group(2).lower() if pm else "")))
    return out
def unit(r):
    """devolve dict {'kg':€/kg,'L':€/L,'un':€/un} conforme possivel"""
    size=r["size"].lower().replace(",",".");p=r["p"];o={}
    if "quant. m" in size or "aprox" in size: o["kg"]=p; return o
    if r.get("st")=="p" and r["per"] is None and re.search(r"kg\b",size): o["kg"]=p; return o
    pu=r["pu"]
    if r["per"] is not None and pu in("kg",): o["kg"]=r["per"]
    if r["per"] is not None and pu in("lt","l"): o["L"]=r["per"]
    m=re.search(r"(\d+)\s*x\s*([\d.]+)\s*(kg|gr|g|lt|l|cl|ml)\b",size)
    if m: amt=int(m.group(1))*float(m.group(2)); u=m.group(3)
    else:
        m=re.search(r"([\d.]+)\s*(kg|gr|g|lt|l|cl|ml|un)\b",size)
        if m: amt=float(m.group(1)); u=m.group(2)
        else: amt=None
    if amt:
        f={"kg":("kg",1),"gr":("kg",.001),"g":("kg",.001),"lt":("L",1),"l":("L",1),"cl":("L",.01),"ml":("L",.001),"un":("un",1)}[u]
        if amt*f[1]>0: o.setdefault(f[0],p/(amt*f[1]))
    if r["per"] is not None and pu=="un": o.setdefault("un",r["per"])
    return o
def pick(rows,inc,exc,meas,name_q=''):
    kind,amt=meas
    good=[]
    for r in rows:
        n=r["n"]
        if not re.search(inc,n,re.I): continue
        if exc and re.search(exc,n,re.I): continue
        if re.search(r"biol[oó]gic|\bbio\b|desidrat|gourmet|palitos|air ?fryer|congelad" if not re.search("congel",inc+name_q) else r"biol[oó]gic|\bbio\b|gourmet",n,re.I) and not re.search("bio|tofu|tempeh",name_q,re.I): continue
        if kind in("kg","L") or (kind=="un" and amt>=12):
            uu=unit(r)
            if kind not in uu: continue
            r=dict(r,c=uu[kind]*amt)
        else: r=dict(r,c=r["p"]*amt)
        good.append(r)
    top=sorted(good[:10],key=lambda x:x["c"])[:4]
    if not top: return None
    cs=sorted(x["c"] for x in top)
    return dict(cost=round(statistics.median(cs),2),used=[(x["n"],x["size"],x["p"],x["per"],x["pu"]) for x in top])
def job(name):
    q,inc,exc,meas=S[name];res={}
    for st,f in(("continente",cont),("pingodoce",pingo)):
        try: res[st]=pick(f(q),inc,exc,meas,q+' '+name)
        except Exception as e: res[st]=None
    return name,res
if __name__=="__main__":
    names=sys.argv[1:] or list(S)
    R={}
    with cf.ThreadPoolExecutor(6) as ex:
        for n,r in ex.map(job,names): R[n]=r; print(n, {k:(v and v["cost"]) for k,v in r.items()},flush=True)
    json.dump(R,open(''+__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/res.json' if not sys.argv[1:] else ''+__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/res_part.json','w'),ensure_ascii=False,indent=1)
