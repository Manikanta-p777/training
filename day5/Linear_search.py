def linear_search(l,t):
    for i in range(len(l)):
        if t==l[i]:
            return i
    return -1

n=list(map(int,input().split()))
t=int(input())
res=linear_search(n,t)
print("Not Found") if res==-1 else print(f"Found ele at {res} index")