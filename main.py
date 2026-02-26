from collections import deque
import random
import argparse

GRID_SIZE = 10
OBSTACLE_PROB = 0.2

def generate_grid(n, obstacle_prob):
    grid = [[0 for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if random.random() < obstacle_prob:
                grid[i][j] = 1  # obstacle
    return grid

def bfs_shortest_path(grid, start, goal):
    n = len(grid)
    q = deque([start])
    parent = {start: None}
    dirs = [(1,0), (-1,0), (0,1), (0,-1)]

    while q:
        x, y = q.popleft()
        if (x, y) == goal:
            break
        for dx, dy in dirs:
            nx, ny = x + dx, y + dy
            if 0 <= nx < n and 0 <= ny < n and grid[nx][ny] == 0:
                if (nx, ny) not in parent:
                    parent[(nx, ny)] = (x, y)
                    q.append((nx, ny))

    if goal not in parent:
        return None

    path = []
    cur = goal
    while cur is not None:
        path.append(cur)
        cur = parent[cur]
    return path[::-1]

def print_grid(grid, player, bot):
    n = len(grid)
    for i in range(n):
        row = ""
        for j in range(n):
            if (i, j) == player:
                row += "P "
            elif (i, j) == bot:
                row += "B "
            elif grid[i][j] == 1:
                row += "# "
            else:
                row += ". "
        print(row)
    print()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Grid chase using BFS")
    parser.add_argument("--size", type=int, default=10)
    parser.add_argument("--obstacles", type=float, default=0.2)
    args = parser.parse_args()

    random.seed(42)

    grid = generate_grid(args.size, args.obstacles)

    player = (0, 0)
    bot = (args.size - 1, args.size - 1)
    grid[player[0]][player[1]] = 0
    grid[bot[0]][bot[1]] = 0

    print("Initial grid:")
    print_grid(grid, player, bot)

    path = bfs_shortest_path(grid, bot, player)

    if path is None:
        print("Bot cannot reach player due to obstacles.")
    else:
        print("Bot path to player:")
        print(path)