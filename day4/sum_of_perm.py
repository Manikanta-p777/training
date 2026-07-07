n=input()

s1="".join(sorted(n))
s2="".join(sorted(n),reverse=True)
print(int(s1)+int(s2))