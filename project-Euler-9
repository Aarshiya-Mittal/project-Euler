import math
def pyth(a,b,c):
    if a**2 + b**2 == c**2:
        return True
n=1000
def factor(n):
    L=[1,n]
    for i in range(2, math.floor(n**0.5 + 1)):
        if n%i==0:
            L.append(i)
            L.append(n//i)
            #n=n//i
    fac=[]
    for i in L:
        if i not in fac:
            fac.append(i)
    return fac
def pyth_triplet(x):
    for m in  factor(x/2):
        for n in factor(x/2):
            if n!=m:
                if m*(m+n)==500:
                    c=m**2+n**2
                    if m**2-n**2<2*m*n:
                        a=m**2-n**2
                        b=2*m*n
                    else:
                        a=2*m*n
                        b=m**2-n**2
                    if pyth(a,b,c):
                        return a*b*c
print(factor(n))
print(pyth_triplet(n))
