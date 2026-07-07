l=[3,2,1,3,2]
for i in range(len(l)-1):
    min=l[i]
    for j in range(i+1,len(l)):
        if l[j]<min:
            min=l[j]
            l[i],l[j]=l[j],l[i]  
print(l)