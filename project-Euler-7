#in order to find 10001st prime, we need x s.t. pi(x)=x/lnx=10000 i.e. the prime-counting function
#also, we know that nth-prime i.e. pn>nln for large n and pn<nln+nlnlnn for n>=6
from math import log, floor

import math

n=int(input('? '))

def prime(num):
        for i in range(2, math.floor(num**0.5+1)):
            if num%i==0:
                return False
        return True


'''
def nthprime(n):
    for i in range(2, floor(n*log(n)+n*log(log(n)))+1):
        if prime(i):
            if floor(i/log(i))==n-1:
                return i
print(nthprime(10001))'''


def nthprime(n):
    L = [2,]
    for i in range(3, floor(n*log(n)+n*log(log(n)))+1):
        if prime(i):
            L.append(i)
    return L

print(nthprime(n)[n-1])
