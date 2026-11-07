n,k = map(int,input().split())
nums = list(map(int,input().split()))

maxs = 0

for i in range(len(nums)-k+1):
    best = nums[i:i+k].count(1)
    maxs = max(maxs,best)
print(maxs)
