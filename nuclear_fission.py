from collections import defaultdict, deque

def min_cell_power(startingPower, process, root="A"):
    """
    startingPower: int
    process: dict[str, list[str]]  parent -> children
    return minimum power among all cells after division
    """
    if not process or root not in process:
        return startingPower
    
    max_depth = 0
    q = deque([(root, 0)])

    while q:
        node, depth = q.popleft()
        max_depth = max(max_depth, depth)

        for child in process.get(node, []):
            q.append((child, depth + 1))

    return startingPower // (2 ** max_depth)


# ---------------- TEST CASES ----------------

def run_tests():
    startingPower = 8000
    process = {
        "A": ["B"],
        "B": ["C", "D", "Z"],
        "C": ["E", "F"]
    }
    assert min_cell_power(startingPower, process, root="A") == 1000

    # no division
    assert min_cell_power(64, {}, root="A") == 64

    # single chain depth 3: A->B->C->D => 64/(2^3)=8
    process2 = {"A": ["B"], "B": ["C"], "C": ["D"]}
    assert min_cell_power(64, process2, root="A") == 8

    print("All tests passed ✅")

if __name__ == "__main__":
    run_tests()
