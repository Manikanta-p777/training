from collections import Counter
n=int(input())
l=list(map(int,input().split()))
d=Counter(l)

for i,j in d.items():
    if j>len(l)//2:
        print(i)
        break 
else:
    print(-1)