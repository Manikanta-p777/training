n=int(input())
l=list(map(int,input().split()))

count=0
for i in range(1,n+1):
    if i not in l:
        count+=1

print(count)