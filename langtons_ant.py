#!/usr/bin/env python3
"""Langton's Ant — simple rule, emergent complexity."""
import sys

def simulate(steps=11000, w=80, h=40):
    grid = [[0]*w for _ in range(h)]
    x, y, d = w//2, h//2, 0  # 0=up,1=right,2=down,3=left
    dx, dy = [(0,-1),(1,0),(0,1),(-1,0)], None
    path = set()
    for s in range(steps):
        if 0<=y<h and 0<=x<w:
            if grid[y][x] == 0: d = (d+1)%4
            else: d = (d-1)%4
            grid[y][x] ^= 1
            path.add((x,y))
        x += dx[d][0]; y += dx[d][1]
    return grid, len(path)

def display(grid):
    for row in grid: print("".join("█" if c else " " for c in row))

def cli():
    steps = int(sys.argv[1]) if len(sys.argv)>1 else 11000
    grid, visited = simulate(steps)
    display(grid)
    print(f"Steps: {steps}, Cells visited: {visited}")

if __name__ == "__main__": cli()
