"""Was kostet es, die Steuerstufen zusammen mit dem Grundfreibetrag zu verschieben? (Posten T05)

Aufruf: python3 recherche/tarif_verschiebung.py. Nur Standardbibliothek.
Vereinfachte Verteilung der Einkommen (Dagum), angepasst an vier Schätzungen des ZEW (Quelle Q43, S. 5 und 7), Stand 2028.
Umgerechnet auf eine Wirtschaft so groß wie 2025 (4530 zu 4976 Mrd. Euro). Eine zweite Rechnung mit einer anderen
Verteilung (Lognormal) ergab 9,5, 19 und 24 Mrd. Euro. Diese Werte stehen in der Tabelle. Kein Ersatz für ein Steuermodell."""
import math
n=3000; ys=[math.exp(math.log(3000)+i*(math.log(3e6)-math.log(3000))/(n-1)) for i in range(n)]; lw=math.log(ys[1]/ys[0])
def t(y,g,a,b,c=277825.):
    s=0
    if y>g: z=min(y,a)-g; s+=.14*z+(.2397-.14)*z*z/2/(a-g)
    if y>a: z=min(y,b)-a; s+=.2397*z+(.42-.2397)*z*z/2/(b-a)
    if y>b: s+=.42*(min(y,c)-b)
    if y>c: s+=.45*(y-c)
    return s
diff={}
def D(a,b):
    if (a,b) not in diff: diff[a,b]=[t(y,*a)-t(y,*b) for y in ys]
    return diff[a,b]
def dichte(p):
    N,a,b,q=[math.exp(v) for v in p]; o=[]
    for y in ys:
        x=(y/b)**a; o.append(N*a*q*x**q/(x+1)**(q+1)*lw)
    return o
t26=(12348,17799,69878);e=(12900,17800,70600);A=(13062,18828,70600);B=(13062,18828,73918)
Z=[(t26,(12900,17799,69878),4.8),(e,A,5.5),(A,B,3.0),(t26,tuple(1.058*x for x in t26)+(277825*1.058,),14.1)]
K=lambda d,a,b:sum(x*w for x,w in zip(d,D(a,b)))/1e3
def f(p):
    try: d=dichte(p)
    except OverflowError: return 9
    return sum(((K(d,a,b)-z)/z)**2 for a,b,z in Z)
def nm(x0):
    S=[x0]+[[v+(.25 if i==j else 0) for j,v in enumerate(x0)] for i in range(4)]; S=sorted((f(x),x) for x in S)
    for _ in range(350):
        m=[sum(x[1][j] for x in S[:-1])/4 for j in range(4)]; w=S[-1][1]; P=lambda k:[m[j]+k*(m[j]-w[j]) for j in range(4)]
        r=P(1);fr=f(r)
        if fr<S[0][0]: q=P(2);fq=f(q); S[-1]=min((fr,r),(fq,q))
        elif fr<S[-2][0]: S[-1]=(fr,r)
        else:
            q=P(-.5);fq=f(q)
            if fq<S[-1][0]: S[-1]=(fq,q)
            else: b=S[0][1]; S=[S[0]]+[(f(v),v) for v in [[(b[j]+x[1][j])/2 for j in range(4)] for x in S[1:]]]
        S.sort()
    return S[0]
for s in ((45,2.5,38000,.6),):
    c,p=nm([math.log(v) for v in s]); d=dichte(p); print([round(math.exp(v),2) for v in p],'Abw',round(c,5),[round(K(d,a,b),2) for a,b,_ in Z])
    print('BMF-Probe 2 % (2,94 bis 3,07):',round(K(d,(12096,17443,68480),(12096,17443*1.02,68480*1.02)),2))
    for nme,a,b in (('guenstig',19900,72700),('mittel',17800*15000/12900,70600*15000/12900),('unguenstig',17443*15000/12096,68480*15000/12096)):
        print('  ',nme,round(K(d,(15000,17800,70600),(15000,a,b))*4530/4976,1))
