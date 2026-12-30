import sys
input =  sys.stdin.readline

T = int(input())
out = []
INF = float('inf')

def dist(x, y):
    ret = 0
    for i in range(4):
        if x[i] != y[i]:
            ret += 1
    return ret

for _ in range(T):
    res = INF
    N = int(input())
    mbti = input().split()

    if N>32: 
        out.append(0)
        continue
    
    for i in range(N):
        for j in range(i+1, N):
            for k in range(j+1, N):
                A, B, C = mbti[i], mbti[j], mbti[k]

                tmp = dist(A, B) + dist(B, C) + dist(C, A)
                res = min(res, tmp)
    out.append(res)

print('\n'.join(map(str, out)))