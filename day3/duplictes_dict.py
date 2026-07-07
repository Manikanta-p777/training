from collections import Counter
n=input()
d=Counter(n)
for i,j in d.items():
    if j>1:
        print("{}-{}".format(i,j),end=" ")
