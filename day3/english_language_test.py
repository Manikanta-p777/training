from collections import Counter
s=input().split()
n=int(input())
d=Counter(s)
res=[]
for i,j in d.items():
    if j>=n:
        res.append(i)
res.sort()
print(" ".join(res))