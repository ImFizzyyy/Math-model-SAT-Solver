import time
from pysat.formula import WCNF
from pysat.examples.rc2 import RC2
from itertools import combinations

SIZE = 6
VALUES = range(1, 6)

def var(r, c, v):
    return (r * SIZE + c) * 5 + v

def neighbors(r, c):
    dirs = [(-1,0),(1,0),(0,-1),(0,1)]
    res = []
    for dr, dc in dirs:
        nr, nc = r+dr, c+dc
        if 0 <= nr < SIZE and 0 <= nc < SIZE:
            res.append((nr,nc))
    return res

def model_to_grid(model):
    grid = [[0]*SIZE for _ in range(SIZE)]
    model = set(model)

    for r in range(SIZE):
        for c in range(SIZE):
            for v in VALUES:
                if var(r,c,v) in model:
                    grid[r][c] = v
    return grid

def solve_maxsat():

    wcnf = WCNF()

    for r in range(SIZE):
        for c in range(SIZE):
            lits = [var(r,c,v) for v in VALUES]

            wcnf.append(lits)

            for a, b in combinations(lits, 2):
                wcnf.append([-a, -b])

    for r in range(SIZE):
        for c in range(SIZE):
            neigh = neighbors(r,c)

            for N in range(2, 6):
                for k in range(1, N):
                    support_clause = [var(nr,nc,k) for (nr,nc) in neigh]
                    wcnf.append([-var(r,c,N)] + support_clause)

    for r in range(SIZE):
        for c in range(SIZE):
            for v in VALUES:
                wcnf.append([var(r,c,v)], weight=v)

    print("Running..")
    start_time = time.time()

    rc2 = RC2(wcnf)
    model = rc2.compute()

    end_time = time.time()
    elapsed = end_time - start_time

    grid = model_to_grid(model)
    total = sum(sum(row) for row in grid)

    print("\nBest Grid Found")
    print("Maximum Sum = ", total)

    for row in grid:
        print(row)

    print("\nSolver Runtime:")
    print(f"{elapsed:.2f} seconds")

    minutes = elapsed / 60
    print(f"({minutes:.2f} minutes)")

if __name__ == "__main__":
    solve_maxsat()