n=input()
dot=0
flag=0
sym=0

for i in n:
    if (i>="A" and i<="Z") or (i>="a" and i<="z") or (i>="0" and i<="9") or i=="_":
        continue
    elif i=="@":
        sym+=1
    elif i==".":
        dot+=1
    else:
        falg=1
        break
if dot==1 and sym==1 and flag==0:
    print(n.split("@")[1])
else:
    print("Not valid")
