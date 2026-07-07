n=int(input())
l=list(map(int,input().split()))
flag=False
for i in n:
    if n.count(i)>1:
        print(i)
        flag=True
        break
if flag==False:
    print(-1)