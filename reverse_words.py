def reverse_words(s: str) -> str:
    """
    Reverse the order of words in the string.
    """
    words = s.split()
    words.reverse()
    return " ".join(words)


# ---------------- TEST CASES ----------------

def run_tests():
    assert reverse_words("a cat has a ball") == "ball a has cat a"
    assert reverse_words("hello") == "hello"
    assert reverse_words("") == ""
    assert reverse_words("  a   cat   ") == "cat a"     # handles extra spaces
    assert reverse_words("one  two   three") == "three two one"

    print("All tests passed ✅")

if __name__ == "__main__":
    run_tests()
