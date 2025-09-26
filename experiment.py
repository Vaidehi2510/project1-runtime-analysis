import time, math, random

def run_once(n):
    a = [random.random() for _ in range(n+1)]
    b = [random.random() for _ in range(n+1)]
    c = [random.random() for _ in range(n+1)]
    step_k = max(1, int(math.floor(math.log(math.log(max(3, n))))))  # ensure >=1
    s = 0.0
    start = time.perf_counter()
    for i in range(1, n+1):
        j = i
        while j < n:
            k = j
            while k < n:
                s += a[i] * b[j] * c[k]
                k += step_k
            step_j = max(1, int(math.floor(math.log(j + 10.0))))
            j += step_j
    elapsed = time.perf_counter() - start
    return elapsed, s

def main():
    # pick values of n you want to test
    ns = [100, 200, 400, 500, 700, 800, 1600, 2500]
    trials = 3   # how many times to repeat each n
    results = []

    for n in ns:
        times = []
        for t in range(trials):
            elapsed, s = run_once(n)
            times.append(elapsed)
        avg = sum(times) / len(times)
        print(f"n={n}, trials={['{:.6f}'.format(x) for x in times]}, avg={avg:.6f} s")
        results.append((n, avg))

    # final summary
    print("\nSummary of results:")
    print(f"{'n':>8} {'AverageTime(s)':>18}")
    for n, avg in results:
        print(f"{n:8d} {avg:18.6f}")

if __name__ == "__main__":
    main()
