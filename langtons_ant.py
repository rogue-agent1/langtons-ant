#!/usr/bin/env python3
"""Langton's Ant cellular automaton."""
import sys

def simulate(size=80, steps=11000):
    grid = [[0]*(size) for _ in range(size)]
    x, y, d = size//2, size//2, 0  # d: 0=up,1=right,2=down,3=left
    dx, dy = [0,1,0,-1], [-1,0,1,0]
    for step in range(steps):
        if grid[y][x] == 0:
            d = (d + 1) % 4  # turn right
            grid[y][x] = 1
        else:
            d = (d - 1) % 4  # turn left
            grid[y][x] = 0
        x = (x + dx[d]) % size
        y = (y + dy[d]) % size
    return grid

def render(grid):
    for row in grid:
        print(''.join('█' if c else ' ' for c in row))

if __name__ == '__main__':
    import argparse
    p = argparse.ArgumentParser()
    p.add_argument('-s', '--size', type=int, default=60)
    p.add_argument('-n', '--steps', type=int, default=11000)
    args = p.parse_args()
    render(simulate(args.size, args.steps))
    print(f"\n{args.steps} steps on {args.size}x{args.size} grid")
