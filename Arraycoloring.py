t = int(input())

for _ in range(t):
    n = int(input())
    nums = list(map(int,input().split()))
    nums.sort()

    left = 0
    right = len(nums)-1

    ans = 0

    while left <= right:
        ans += nums[right] - nums[left]
        left += 1
        right -= 1

    print(ans)
