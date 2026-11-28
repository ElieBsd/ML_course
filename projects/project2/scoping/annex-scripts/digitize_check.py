import re,sys,collections,numpy as np
s=open(sys.argv[1]).read()
groups=collections.defaultdict(list)
for a in re.findall(r'<path([^>]*)/?>',s):
    d=re.search(r' d="([^"]*)"',a); tr=re.search(r'transform="([^"]*)"',a)
    if not d or not tr: continue
    pts=[tuple(map(float,p)) for p in re.findall(r'[ML] ([-\d.]+) ([-\d.]+)',d.group(1))]
    st=re.search(r'stroke:([^;"]*)',a)
    groups[tr.group(1)].append((pts,st.group(1) if st else None))
names={'12.15':'blue','17.25':'green','100%':'orange'}
for T,items in groups.items():
    grid=sorted({p[0][1] for p,st in items if len(p)==2 and abs(p[0][1]-p[1][1])<1e-6 and abs(p[0][0]-p[1][0])>300})
    xt=sorted({p[0][0] for p,st in items if len(p)==2 and abs(p[0][0]-p[1][0])<1e-6 and 2.5<abs(p[0][1]-p[1][1])<4})
    curves=[(p,st) for p,st in items if len(p)>50]
    if not curves: continue
    # inner gridlines = 1e-3 and 1e-1 (exclude axis frame = min/max)
    g=[y for y in grid if y not in (min(grid),max(grid))]
    y3,y1=g[0],g[-1]
    x0,dx=xt[0],(xt[1]-xt[0])/100
    print('axis',T[-20:],'grid',g,'x0',x0,'dx/pattern',round(dx,5))
    for p,st in curves:
        xs=np.array([q[0] for q in p]); ys=np.array([q[1] for q in p])
        idx=np.round((xs-x0)/dx).astype(int); logp=-3+2*(ys-y3)/(y1-y3)
        col=[v for k,v in names.items() if st and st.startswith('rgb('+k)]
        print(f'  n={len(p)} zeros(<1e-6)={int((10**logp<1e-6).sum())} idx[{idx.min()},{idx.max()}] P_b range [{10**logp.min():.1e},{10**logp.max():.2f}] median {10**np.median(logp):.1e} non-integer-idx-err {np.abs((xs-x0)/dx-idx).max():.3f}')
