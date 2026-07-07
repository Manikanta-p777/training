s=input().lower()
r=""
for i in range(97,123):
    if chr(i) not in s:
        r+=chr(i)

print(r) if r else print("0")