t = int(input())
for i in range(t):
    a,b = map(int,input().split())

    diff = abs(a-b)

    if diff % 10 == 0:
        print(int(diff / 10))
    elif diff % 10 != 0:
        print((int(diff // 10 ) + 1))
