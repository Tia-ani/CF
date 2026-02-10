import sys
input = sys.stdin.readline

t = int(input())
for _ in range(t):
    n = int(input())
    p = list(map(int, input().split()))

    # Precompute suffix maximums
    suffix_max = [0] * n
    suffix_max[-1] = p[-1]
    for i in range(n - 2, -1, -1):
        suffix_max[i] = max(suffix_max[i + 1], p[i])

    # Find first position where we can improve
    l = -1
    for i in range(n):
        if suffix_max[i] > p[i]:
            l = i
            break

    # If improvement possible, reverse the segment
    if l != -1:
        # Find the rightmost position of suffix_max[l]
        r = n - 1
        while p[r] != suffix_max[l]:
            r -= 1
        p[l:r + 1] = reversed(p[l:r + 1])

    print(*p)
