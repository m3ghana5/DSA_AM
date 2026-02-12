# LEARN UNION FIND

class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n
        self.components = n

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        
        if self.rank[ra] < self.rank[rb]:
            self.parent[ra] = rb
        elif self.rank[ra] > self.rank[rb]:
            self.parent[rb] = ra
        else:
            self.parent[rb] = ra
            self.rank[ra] += 1

        
        self.components -= 1
        return True



def make_connected(n, connections):
    """
    Return min operations to connect all computers, else -1.
    """
    if n <= 1:
        return 0
    
    if len(connections) < n - 1:
        return -1
    
    uf = UnionFind(n)
    for a, b in connections:
        uf.union(a, b)

    return uf.components - 1


# ---------------- TEST CASES ----------------

def run_tests():
    assert make_connected(4, [[0,1],[0,2],[1,2]]) == 1
    assert make_connected(6, [[0,1],[0,2],[0,3],[1,2],[1,3]]) == 2
    assert make_connected(6, [[0,1],[0,2],[0,3],[1,2]]) == -1
    assert make_connected(1, []) == 0
    assert make_connected(2, [[0,1]]) == 0
    assert make_connected(3, [[0,1],[1,2]]) == 0

    print("All tests passed ✅")

if __name__ == "__main__":
    run_tests()
