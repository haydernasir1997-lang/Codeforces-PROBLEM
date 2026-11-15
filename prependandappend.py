t = int(input())

for _ in range(t):
    n = int(input()) 
    s = input()

    left = 0
    right = len(s) - 1 

    if n > 2:
        for i in range(n):
            if left > right:
                print(0)
                break
            elif s[left] != s[right]:
                left += 1
                right -= 1

            elif s[left] == s[right]:
                break
        if left <= right:
            print(len(s[left : right]) + 1)

    elif n <= 2:
        if n == 2:
            if s[0] == s[1]:
                print(2)
            elif s[0] != s[1]:
                print(0)
        else:
            print(1)
