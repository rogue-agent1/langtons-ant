import argparse, sys, time

def main():
    p = argparse.ArgumentParser(description="Langton's Ant")
    p.add_argument("-s", "--size", type=int, default=40)
    p.add_argument("-n", "--steps", type=int, default=500)
    p.add_argument("--delay", type=float, default=0.02)
    p.add_argument("--snapshot", action="store_true", help="Print final state only")
    args = p.parse_args()
    s = args.size
    grid = [[0]*s for _ in range(s)]
    x, y, d = s//2, s//2, 0  # 0=up,1=right,2=down,3=left
    dx = [0, 1, 0, -1]
    dy = [-1, 0, 1, 0]
    for step in range(args.steps):
        if grid[y][x] == 0:
            d = (d + 1) % 4
            grid[y][x] = 1
        else:
            d = (d - 1) % 4
            grid[y][x] = 0
        x = (x + dx[d]) % s
        y = (y + dy[d]) % s
        if not args.snapshot and step % 10 == 0:
            sys.stdout.write("\033[H\033[J")
            print(f"Step {step}")
            for row in grid:
                print("".join("█" if c else " " for c in row))
            time.sleep(args.delay)
    if args.snapshot:
        for row in grid:
            print("".join("█" if c else " " for c in row))
        print(f"Steps: {args.steps}, Ant at ({x},{y})")

if __name__ == "__main__":
    main()
