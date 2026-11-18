'''
n=int(input('? '))
def prime_fac(num, memo={}):
    for i in range(num,1,-1):
        if num%i==0:
            if i==2:
                print(i)
                continue
            elif i%2==0:
                continue
            else:
                for l in range(3, int(i**0.5)+1,2):
                    if i%l==0:
                        break    
                else:
                    return i
                
L2=prime_fac(n)
print(L2)
'''

'''
num=int(input('? '))
def factor(n, memo={}):
    if n in memo.keys():
        return memo[n]
    for i in range(n, 0, -1):
        memo[n]=[]
        if n%i==0 and i not in memo[n]:
            memo[n].append(i)
            for j in factor(i, memo):
                if j not in memo[n]:
                    memo[n].append(j)
    return memo[n]

def prime_fac(num, memo={}):
    fac=factor(num)
    if num in memo.keys():
        return memo[num]
    for i in fac[::-1]:
        if len(factor(i))==2:
            memo[num].append(i)
    return memo[num][0]

print(prime_fac(num))
'''

#600851475143
#fuck ahaan

import math
n=int(input('? '))
def prime(num):
        for i in range(2, math.floor(num**0.5+1)):
            if num%i==0:
                return False
        return True
def factor(n):
    L=[]
    if n%2==0:
        L.append(2)
    for i in range(3, math.floor(n**0.5 + 1)):
        if n%i==0:
            L.append(i)
            if prime(n//i):
                L.append(n//i)
            n=n//i
    fac=[]
    for i in L:
        if i not in fac:
            fac.append(i)
    return max(fac)

print(factor(n))
