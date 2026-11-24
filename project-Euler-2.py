#code for fibonacci series
L=[]
def rec_fibo(n):
        if n==1:
            x=1
        elif n==2:
            x=2
        elif n>2:    
            x=rec_fibo(n-2)+rec_fibo(n-1)
        return x
def print_fibo(n):
    rec_fibo(n)
    for i in range (1, n+1):
        a=rec_fibo(i)
        L.append(a)
    return L



#code for solving question
i=1
while True:
    if rec_fibo(i)<=4000000:
        i+=1
    elif rec_fibo(i)>4000000:
        print(i)
        break
L1=print_fibo(i)
sum=0
for l in L1:
    if l%2==0:
        sum+=l
print(sum)
