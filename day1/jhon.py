n=int(input())
def sum_of_digits(n):
    sum=0
    while n>0:
        digit=n%10
        sum+=digit
        n=n//10
    return sum

def find_x(n):
    for i in range(2*n,10**8,n):
        if sum_of_digits(i)==n:
            return i 
    return -1

res=find_x(n)
print(res)