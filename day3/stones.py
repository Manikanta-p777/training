no_of_stones=int(input())
common_stones=int(input())
weigths=list(map(int,input().split()))

s2=set(range(1,no_of_stones+1))

print(s2-set(weigths))