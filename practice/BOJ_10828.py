from collections import deque

queue = deque()

n = int(input())

for _ in range(n):
    c = input().split()
    
    if c[0] == 'push':
        queue.append(c[1])
    elif c[0] == 'pop':
        print(queue.pop() if queue else -1)
    elif c[0] == 'size':
        print(len(queue))
    elif c[0] == 'empty':
        print(0 if queue else 1)
    elif c[0] == 'top':
        print(queue[-1] if queue else -1)
    elif c[0] == 'back':
        print(queue[0] if queue else -1)
