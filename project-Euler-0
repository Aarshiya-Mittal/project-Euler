n=int(input('Enter the number of squares upto which you wish to compute sum of even nd odd squares : '))
def sum_of_squares(num):
    sum_of_sq=num*(num+1)*(2*num+1)//6
    return sum_of_sq
sum_of_sq_total=sum_of_squares(n)
if n%2==0:
    sum_even_sq=4*(sum_of_squares(n/2))
    sum_odd_sq=sum_of_sq_total-sum_even_sq
else:
    sum_even_sq=4*(sum_of_squares((n-1)/2))
    sum_odd_sq=sum_of_sq_total-sum_even_sq

print('Sum of all Odd Squares till', n, 'is', sum_odd_sq)
print('Sum of all Even Squares till', n, 'is', sum_even_sq)
print('Sum of all Squares till', n, 'is', sum_of_sq_total)
