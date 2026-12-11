# Delprove 4 - hjelpeprogram (MA-224)
# 1 RSA knekk  2 RSA gyldig  3 Kanal  4 Hamming  5 Syndrom

class Tilbake(Exception):
    pass

def inp(t):
    s=input(t)
    if s=="":
        raise Tilbake()
    return s

def tall(t):
    return int(inp(t))

def mulmod(a,b,m):
    a=a%m
    b=b%m
    r=0
    while b>0:
        if b%2==1:
            r=(r+a)%m
        a=(a+a)%m
        b=b//2
    return r

def powmod(b,e,m):
    r=1%m
    b=b%m
    while e>0:
        if e%2==1:
            r=mulmod(r,b,m)
        b=mulmod(b,b,m)
        e=e//2
    return r

def inv(x,m):
    a=m
    b=x%m
    c=0
    d=1
    while b!=0:
        q=a//b
        t=a-q*b
        a=b
        b=t
        t=c-q*d
        c=d
        d=t
    if a!=1:
        return -1
    return c%m

def minfaktor(n):
    if n%2==0:
        return 2
    k=3
    while k*k<=n:
        if n%k==0:
            return k
        k=k+2
    return n

def rsa_knekk():
    n=tall("n: ")
    x=tall("x: ")
    p=minfaktor(n)
    q=n//p
    phi=(p-1)*(q-1)
    y=inv(x,phi)
    M=tall("M (kryptert): ")
    m=powmod(M,y,n)
    print("p,q =",p,q," phi =",phi)
    print(">>> y =",y)
    print(">>> m =",m)
    if powmod(m,x,n)==M:
        print("sjekk OK")
    else:
        print("SJEKK FEILET")

def rsa_gyldig():
    print("Tom EXE = tilbake til meny")
    while True:
        x=tall("x: ")
        if x==0:
            return
        y=tall("y: ")
        p=tall("p: ")
        q=tall("q: ")
        n=tall("n: ")
        feil=""
        if minfaktor(p)!=p:
            feil="p ikke primtall"
        elif minfaktor(q)!=q:
            feil="q ikke primtall"
        elif p*q!=n:
            feil="p*q != n"
        elif x%2==0:
            feil="x partall"
        else:
            r=mulmod(x,y,(p-1)*(q-1))
            if r!=1:
                feil="x*y mod phi = "+str(r)
        if feil=="":
            print(">>> GYLDIG (kryss av)")
        else:
            print(">>> UGYLDIG:",feil)

def binom(n,k):
    r=1
    for i in range(k):
        r=r*(n-i)//(i+1)
    return r

def kanal():
    p=float(inp("p (bitfeil): "))
    w=inp("w (sendt): ")
    n=len(w)
    s=1-p
    print("a) ingen feil:",round(s**n,3))
    t=0
    for k in range(4):
        t=t+binom(n,k)*(p**k)*(s**(n-k))
        if k>0:
            print("hoyst",k,"feil:",round(t,3))
    r=inp("r (mottatt): ")
    d=0
    for i in range(n):
        if w[i]!=r[i]:
            d=d+1
    print("d =",d)
    print("c) P(motta r):",round((p**d)*(s**(n-d)),3))

def hd(a,b):
    d=0
    for i in range(len(a)):
        if a[i]!=b[i]:
            d=d+1
    return d

def hamming():
    print("Skriv strengene, tom linje = ferdig")
    L=[]
    while True:
        s=input("streng: ")
        if s=="":
            break
        L.append(s)
    mn=99
    mx=0
    for i in range(len(L)):
        for j in range(i+1,len(L)):
            d=hd(L[i],L[j])
            if d<mn:
                mn=d
            if d>mx:
                mx=d
    print(">>> l_min =",mn)
    print(">>> l_max =",mx)

def syndrom():
    k=tall("antall rader i G: ")
    G=[]
    for i in range(k):
        G.append(inp("rad "+str(i+1)+": "))
    nn=len(G[0])
    m=nn-k
    A=[]
    for i in range(k):
        A.append(G[i][k:])
    # alle kodeord -> d_min
    dmin=99
    for v in range(1,2**k):
        c=[0]*nn
        for i in range(k):
            if (v>>(k-1-i))&1:
                for j in range(nn):
                    c[j]=(c[j]+int(G[i][j]))%2
        wt=sum(c)
        if wt<dmin:
            dmin=wt
    print("d_min =",dmin)
    print("oppdager",dmin-1,"retter",(dmin-1)//2)
    print("kodeord:",G[0])
    print("ikke-kodeord:","0"*(nn-1)+"1")
    hs="H:"
    for j in range(m):
        h=" "
        for i in range(k):
            h=h+A[i][j]
        for t in range(m):
            if t==j:
                h=h+"1"
            else:
                h=h+"0"
        hs=hs+h
    print(hs)
    r=input("r (tom=ferdig): ")
    if r=="":
        return
    s=[0]*m
    for i in range(k):
        if r[i]=="1":
            for j in range(m):
                s[j]=(s[j]+int(A[i][j]))%2
    for j in range(m):
        s[j]=(s[j]+int(r[k+j]))%2
    ss=""
    for b in s:
        ss=ss+str(b)
    print("syndrom =",ss)
    feil=-1
    if ss!="0"*m:
        for i in range(k):
            if A[i]==ss:
                feil=i
        for j in range(m):
            e=["0"]*m
            e[j]="1"
            if "".join(e)==ss:
                feil=k+j
    e=["0"]*nn
    if feil>=0:
        e[feil]="1"
    elif ss!="0"*m:
        print("fant ikke syndromet!")
    es="".join(e)
    c=""
    for i in range(nn):
        c=c+str((int(r[i])+int(es[i]))%2)
    print("e =",es)
    print("c =",c)

while True:
    print("Tom EXE/AC = meny")
    print("1 RSA knekk")
    print("2 RSA gyldig")
    print("3 Kanal (BSC)")
    print("4 Hamming")
    print("5 G/syndrom")
    v=input("valg (0=slutt): ")
    if v=="0":
        break
    try:
        if v=="1":
            rsa_knekk()
        elif v=="2":
            rsa_gyldig()
        elif v=="3":
            kanal()
        elif v=="4":
            hamming()
        elif v=="5":
            syndrom()
        else:
            continue
        input("[EXE] = meny")
    except Tilbake:
        print("-- tilbake --")
    except KeyboardInterrupt:
        print("-- tilbake --")
    except Exception as e:
        print("Feil i input:",e)
