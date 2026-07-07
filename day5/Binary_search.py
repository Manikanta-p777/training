def binary_search(l,t):
    low=0
    high=len(l)-1
    while low<=high:
        mid=(low+high)//2
        if l[mid]==t:
            return mid
        elif t>l[mid]:
            low=mid+1
        else:
            high=mid-1
    return -1

n=list(map(int,input().split()))
t=int(input())
res=binary_search(n,t)
print("Not Found") if res==-1 else print(f"Found ele at {res} index")