from collections import defaultdict, deque

def total_execution_time(tasks, dependencies):
    graph = defaultdict(list)
    indegree = {t: 0 for t in tasks}

    for u, v in dependencies:
        graph[u].append(v)
        indegree[v] += 1

    q = deque([t for t in tasks if indegree[t] == 0])
    visited = 0

    while q:
        node = q.popleft()
        visited += 1

        for nxt in graph[node]:
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                q.append(nxt)

    if visited != len(tasks):
        raise ValueError("Cycle Detected")
    
    return sum(tasks.values())


def run_tests():
    tasks = {"A": 3, "B": 2, "C": 4, "D": 1}
    deps = [("A", "C"), ("B", "C"), ("C", "D")]
    assert total_execution_time(tasks, deps) == 10

    tasks2 = {"A": 5}
    deps2 = []
    assert total_execution_time(tasks2, deps2) == 5

    tasks3 = {"A": 1, "B": 1}
    deps3 = [("A", "B"), ("B", "A")]
    try:
        total_execution_time(tasks3, deps3)
        assert False
    except ValueError:
        pass

    print("✅ All tests passed")

run_tests()
