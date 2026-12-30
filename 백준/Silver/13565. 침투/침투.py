import sys
input = sys.stdin.readline


from collections import deque

def go():
    global dx, dy
    N, M = map(int, input().split())
    board = [list(input()) for _ in range(N)]

    for i in range(M):
        if board[0][i] == '1': continue

        q = deque()
        q.append((0, i))
        while q:
            x, y = q.popleft()
            for i in range(4):
                nx = x+dx[i]
                ny = y+dy[i]
                if nx<0 or nx>=N or ny<0 or ny>=M or board[nx][ny] == '1': continue
                board[nx][ny] = '1'
                q.append((nx, ny))

                if nx == N-1: return 1

    return 0

dx = [0, 0, -1, 1]
dy = [1, -1, 0, 0]

print(['NO', 'YES'][go()])