l=[12,3,34,10,5]
for i in range(len(l)-1):
    for j in range(len(l)-i-1):
        if l[j]>l[j+1]:
            l[j+1],l[j]=l[j],l[j+1]
print(l)
# TC-O(n**2)