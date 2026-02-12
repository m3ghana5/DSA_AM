from collections import defaultdict, deque

def failed_students(students, friends, sick):
    """
    Return list of students who will fail if `sick` cannot teach/learn.
    Order doesn't matter (we'll compare as sets in tests).
    """
    teaches = defaultdict(list)
    for student, teacher in zip(students, friends):
        if teacher != "Nobody":
            teaches[teacher].append(student)

    failed = set([sick])
    q = deque([sick])

    while q:
        teacher = q.popleft()
        for learner in teaches.get(teacher, []):
            if learner not in failed:
                failed.add(learner)
                q.append(learner)

    return list(failed)

# ---------------- TEST CASES ----------------

def run_tests():
    students = ["Neha", "Karan", "Saket", "Preeti"]
    friends  = ["Karan","Nobody","Preeti","Karan"]
    sick = "Preeti"

    out = failed_students(students, friends, sick)
    assert set(out) == {"Preeti", "Saket"}

    # if the root knower gets sick, everyone fails
    students2 = ["A", "B", "C"]
    friends2  = ["Nobody", "A", "B"]
    out2 = failed_students(students2, friends2, "A")
    assert set(out2) == {"A", "B", "C"}

    # if a leaf gets sick, only that leaf fails
    out3 = failed_students(students2, friends2, "C")
    assert set(out3) == {"C"}

    # disconnected? (shouldn’t happen in strict statement, but handle anyway)
    students3 = ["A", "B"]
    friends3  = ["Nobody", "X"]
    out4 = failed_students(students3, friends3, "X")
    assert set(out4) == {"X", "B"}

    print("All tests passed ✅")

if __name__ == "__main__":
    run_tests()
