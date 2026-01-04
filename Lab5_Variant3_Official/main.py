
from typing import List, Dict
from dataclasses import dataclass

BONUS = 5

def rod_cutting_memo(length: int, prices: List[int]) -> Dict:
    memo = {}
    def dp(n):
        if n == 0:
            return 0, []
        if n in memo:
            return memo[n]
        max_profit = prices[n - 1]
        best_cuts = [n]
        for k in range(1, n):
            p1, c1 = dp(k)
            p2, c2 = dp(n - k)
            if p1 + p2 > max_profit:
                max_profit = p1 + p2
                best_cuts = c1 + c2
        memo[n] = (max_profit, best_cuts)
        return memo[n]

    cut_profit, cuts = dp(length)
    whole_profit = prices[length - 1] + BONUS

    if whole_profit >= cut_profit:
        return {"max_profit": whole_profit, "cuts": [length], "number_of_cuts": 0}
    return {"max_profit": cut_profit, "cuts": cuts, "number_of_cuts": len(cuts) - 1}


def rod_cutting_table(length: int, prices: List[int]) -> Dict:
    dp = [0] * (length + 1)
    cuts = [[] for _ in range(length + 1)]

    for i in range(1, length + 1):
        dp[i] = prices[i - 1]
        cuts[i] = [i]
        for k in range(1, i):
            if dp[k] + dp[i - k] > dp[i]:
                dp[i] = dp[k] + dp[i - k]
                cuts[i] = cuts[k] + cuts[i - k]

    whole_profit = prices[length - 1] + BONUS

    if whole_profit >= dp[length]:
        return {"max_profit": whole_profit, "cuts": [length], "number_of_cuts": 0}
    return {"max_profit": dp[length], "cuts": cuts[length], "number_of_cuts": len(cuts[length]) - 1}


@dataclass
class PrintJob:
    id: str
    volume: float
    priority: int
    print_time: int


@dataclass
class PrinterConstraints:
    max_volume: float
    max_items: int


def optimize_printing(print_jobs: List[Dict], constraints: Dict) -> Dict:
    jobs = [PrintJob(**job) for job in print_jobs]
    cons = PrinterConstraints(**constraints)

    jobs.sort(key=lambda x: -x.priority)

    total_time = 0
    print_order = []
    i = 0

    while i < len(jobs):
        batch = []
        volume_sum = 0
        while (
            i < len(jobs)
            and len(batch) < cons.max_items
            and volume_sum + jobs[i].volume <= cons.max_volume
        ):
            batch.append(jobs[i])
            volume_sum += jobs[i].volume
            i += 1

        total_time += max(job.print_time for job in batch)
        print_order.extend(job.id for job in batch)

    return {"print_order": print_order, "total_time": total_time}


def run_tests():
    print("=== TASK 1 ===")
    tests = [
        (5, [2, 5, 7, 8, 10]),
        (3, [1, 3, 8]),
        (4, [3, 5, 6, 7])
    ]

    for n, prices in tests:
        print("\nLength:", n, "Prices:", prices)
        print("Memo:", rod_cutting_memo(n, prices))
        print("Table:", rod_cutting_table(n, prices))

    print("\n=== TASK 2 ===")
    jobs = [
        {"id": "M1", "volume": 100, "priority": 2, "print_time": 120},
        {"id": "M2", "volume": 150, "priority": 3, "print_time": 90},
        {"id": "M3", "volume": 120, "priority": 1, "print_time": 150},
    ]
    constraints = {"max_volume": 300, "max_items": 2}
    print(optimize_printing(jobs, constraints))


if __name__ == "__main__":
    run_tests()
