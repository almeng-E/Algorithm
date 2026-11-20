
RGB = list(map(int, input().split()))

rgb = []

for x in RGB:
    rgb.append(x/255)

K = 1 - max(rgb)

ans = []
for x in rgb:
    if K == 1:
        ans.append(0)
        continue
    ans.append(round((1-x-K)/(1-K), 5))

ans.append(round(K, 5))

print(' '.join(map(str, ans)))
