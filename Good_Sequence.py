from collections import Counter
n = int(input())
freq = Counter()
for x in input().split():
    freq[int(x)] += 1
ans = 0
for x in freq:
    if freq[x] < x:
        ans += freq[x]
    else:
        ans += freq[x] - x
print(ans)