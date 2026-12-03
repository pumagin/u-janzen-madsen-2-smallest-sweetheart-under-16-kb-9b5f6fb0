import glob,json,os,re
F=re.compile(r'[^\W_]+').findall
M='hap yay sad sorry tir rest anx breathe ang vent exc woohoo lon company bor game'.split()
N=lambda s:[w for w in F(s)if w[0].isupper()]
E=os.getenv
I=E('MAKEFUN_INPUT_DIR','/input')
O=E('MAKEFUN_OUTPUT_DIR','/output')
os.makedirs(O,511,1)
for p in glob.glob(I+'/*.in'):
 c=json.loads(open(p,'rb').read())
 n,m,h,g=c.values()
 d={w.lower()for w in F(g)if len(w)>2}
 r=[w for x in h if x[1]=='s'and{w.lower()for w in F(x[6:])if len(w)>2}&d for w in N(x[6:])]
 y=f"Oh {n}, {M[M.index(m[:3])+1]}! I remember {' '.join(r)}."
 q=[w for w in N(g)]
 open(O+p[len(I):-2]+'out','w').write(json.dumps({'reply':y,'remember':q}))
