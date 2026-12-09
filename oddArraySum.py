t = int(input())
for _ in range(t):
    n = int(input())
    nums = list(map(int,input().split()))

    add = any(i % 2 != 0 for i in nums)
    even = any(k % 2 == 0 for k in nums)

    if (add and even) or (n % 2 and add):
        print("YES")
    else:
        print("NO")
