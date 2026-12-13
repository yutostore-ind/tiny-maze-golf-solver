import os
from collections import deque


def solve(rows, r, c):
    start = goal = None
    for y in range(r):
        for x in range(c):
            if rows[y][x] == "S":
                start = (y, x)
            elif rows[y][x] == "E":
                goal = (y, x)
    dist = {start: 0}
    queue = deque([start])
    while queue:
        y, x = queue.popleft()
        if (y, x) == goal:
            return dist[(y, x)]
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            ny, nx = y + dy, x + dx
            if 0 <= ny < r and 0 <= nx < c and rows[ny][nx] != "#" and (ny, nx) not in dist:
                dist[(ny, nx)] = dist[(y, x)] + 1
                queue.append((ny, nx))
    return -1


def main():
    name, = os.listdir("/input")
    with open("/input/" + name) as f:
        lines = f.read().splitlines()
    answers = []
    i = 1
    while i < len(lines):
        r, c = map(int, lines[i].split())
        i += 1
        rows = lines[i:i + r]
        i += r
        answers.append(str(solve(rows, r, c)))
    with open("/output/" + name[:-3] + ".out", "w") as f:
        f.write("\n".join(answers) + "\n")


main()
