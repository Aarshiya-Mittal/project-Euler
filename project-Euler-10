'''import math
n=int(input('? '))
def is_prime(num):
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
            if is_prime(n//i):
                L.append(n//i)
            n=n//i
    fac=[]
    for i in L:
        if i not in fac:
            fac.append(i)
    return fac
def sieve(n):
    L=list(range(3,n+1,2))[::-1]
    L1=list(range(3,math.floor(n**0.5 + 1),2))
    prime=[2,]
    for j in L1:
        for i in L:
            if i%j==0:
                L.remove(i)
                break
    for i in L:
        if is_prime(i) and i not in prime:
            prime.append(i)
    return sum(prime)
print(sieve(n))'''


#method 2
'''
def primeSum(n):
    sum = 0

    # Check every number from 2 to n
    for i in range(2, n + 1):
        isPrime = True

        # Check divisors only up to sqrt(i)
        j = 2
        while j * j <= i:
            if i % j == 0:
                isPrime = False
                break
            j += 1

        # Add the number if it is prime
        if isPrime:
            sum += i

    return sum


n = 2000000
result = primeSum(n)

print(result)'''

#method 3
#Sieve of Eratosthenes
import math
def sieve(n):
    L=[True,]*(n+1)
    L[0]=False
    L[1]=False
    sum=0
    for i in range(2, math.floor(n**0.5+1)):
        if L[i]:
                for k in range(i*i, n+1, i):
                    L[k]=False
    for j in range(0, n+1):
         if L[j]:
            sum+=j
    return sum
print(sieve(10))
print(sieve(2000000))
