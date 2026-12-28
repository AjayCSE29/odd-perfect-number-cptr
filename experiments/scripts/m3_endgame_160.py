#!/usr/bin/env python3
import math,json
from fractions import Fraction
from mpmath import iv
iv.dps=160
x=4*127*19*7*11*331*97*61*31*13*398581*1093*3*5*307*17
def isprime(n):
    if n<2: return False
    if n%2==0: return n==2
    d=3
    while d*d<=n:
        if n%d==0: return False
        d+=2
    return True
def sigma_pa(p,a):
    return (p**(a+1)-1)//(p-1)
def min_a(p):
    a=1
    while math.gcd(sigma_pa(p,a),x)>2:
        a+=1
        if a>10000: raise RuntimeError('a too large')
    return a
def eff_iv(p,a):
    s=sigma_pa(p,a); P=p**a
    R_num=s; R_den=P
    lnR=iv.log(iv.mpf(str(R_num)))-iv.log(iv.mpf(str(R_den)))
    lnP=iv.log(iv.mpf(str(P)))
    return lnR/lnP
comps=[]
for p in range(3,10001,2):
    if math.gcd(p,x)==1 and isprime(p):
        a=min_a(p)
        e=eff_iv(p,a)
        comps.append((p,a,e))
# verify strict ordering by intervals; refine if needed
comps.sort(key=lambda t: -(float(t[2].a)+float(t[2].b))/2)
bad=[]
for i in range(len(comps)-1):
    if not (comps[i][2].a > comps[i+1][2].b):
        bad.append((i,comps[i][0],comps[i+1][0],comps[i][2],comps[i+1][2]))
print("components",len(comps),"ordering interval collisions",len(bad))
if bad: print("first collision",bad[0])
# abundancy loop, exact rationals
ab=Fraction(1,1); selected=[]; prod=1
for p,a,e in comps:
    nxt=ab*Fraction(p,p-1)
    if nxt < 2:
        ab=nxt; prod*=p**a; selected.append((p,a,e))
    else:
        break
log10=iv.log(iv.mpf(str(prod)))/iv.log(iv.mpf('10'))
print("selected",len(selected),"abundancy",float(ab),ab.numerator.bit_length(),ab.denominator.bit_length())
print("log10 product",log10)
print("product digits",len(str(prod)))
cert={'forbidden_x':str(x),'component_count':len(comps),'ordering_collisions':len(bad),
 'selected_count':len(selected),'abundancy_num':str(ab.numerator),'abundancy_den':str(ab.denominator),
 'abundancy_float':float(ab),'product':str(prod),'product_digits':len(str(prod)),
 'log10_interval':[str(log10.a),str(log10.b)],
 'selected':[{'p':p,'a':a,'eff_low':str(e.a),'eff_high':str(e.b)} for p,a,e in selected]}
json.dump(cert,open('m3/results/efficiency_certificate.json','w'),indent=1)
print("wrote m3/results/efficiency_certificate.json")
