# Time: O(n²)
# Space: O(n)

def arrange_players(players, whoWon):
    """
    Return ordered list of players.
    """
    if not players:
        return []
    
    ordered = [players[0]]

    for p in players[1:]:
        inserted = False

        for i in range(len(ordered) -1, -1, -1):
            if whoWon(p, ordered[i]) == p:
                ordered.insert(i + 1, p)
                inserted = True
                break
        
        if not inserted:
            ordered.insert(0, p)

    return ordered

# ---------------- TEST CASES ----------------

def run_tests():
    strength = {
        "A": 1,
        "B": 3,
        "C": 2,
        "D": 4
    }

    def whoWon(a, b):
        return a if strength[a] > strength[b] else b

    players = ["A", "B", "C", "D"]
    result = arrange_players(players, whoWon)

    for i in range(1, len(result)):
        assert whoWon(result[i], result[i-1]) == result[i]

    print("All tests passed ✅")

if __name__ == "__main__":
    run_tests()
