n=int(input())
w=int(input())
l=list(map(int,input().split()))

# part=set(l[:w])
# print(len(part))
print(len(set(l[:w])))