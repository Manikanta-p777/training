a=input()
d=input()
e=input()
f=input()

while True:
    if d in a:
        a=a.replace(d,"",1)
    elif e in a:
        a=a.replace(e,"",1)
    elif f in a:
        a=a.replace(f,"",1)
    else:
        break

print(len(a))