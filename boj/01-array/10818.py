# a = int(input())
# b = list(map(int, input().split()))

# print(min(b),max(b))

a = int(input())
b = list(map(int, input().split()))

minimum = b[0]
maximum = b[0]

# 여기에 반복문과 조건문 작성
for i in range(1, a):
    if minimum > b[i]:
        minimum = b[i]
    elif maximum < b[i]:
        maximum = b[i]

print(minimum, maximum)