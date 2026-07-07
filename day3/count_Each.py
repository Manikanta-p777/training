from collections import Counter
n=input()
d=Counter(n)
c=""
for i,j in d.items():
    c+=i+str(j)

print("Yes") if len(c)<len(n) else print("No")