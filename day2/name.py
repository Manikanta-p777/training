n=input()
k=n.split()

if len(k)==3:
    print("{}. {}. {}".format(k[0][0],k[1][0],k[2]))
else:
    print("{}. {}".format(k[0][0],k[1]))