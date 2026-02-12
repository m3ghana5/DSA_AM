# NO IDEA WHAT THIS IS

def parse_pattern(pattern):
    tokens = []
    i = 0

    while i < len(pattern):
        if pattern[i] == "(":
            j = pattern.index(")", i)
            group = pattern[i+1:j]
            i = j + 1
        else:
            group = pattern[i]
            i += 1

        quant = ""
        if i < len(pattern) and pattern[i] in "+*":
            quant = pattern[i]
            i += 1

        tokens.append((group, quant))

    return tokens

def match_token(s, pos, token, quant):
    count = 0
    L = len(token)

    while pos + L <= len(s) and s[pos:pos+L] == token:
        pos += L
        count += 1
        if quant == "":
            break

    if quant == "+" and count == 0:
        return -1
    if quant == "" and count == 0:
        return -1

    return pos

def validate_custom(s, pattern):
    tokens = parse_pattern(pattern)

    pos = 0
    for token, quant in tokens:
        new_pos = match_token(s, pos, token, quant)
        if new_pos == -1:
            return False
        pos = new_pos

    return pos == len(s)

def run_tests():
    assert validate_custom("ABABCD", "(AB)+CD") == True
    assert validate_custom("ABCD", "(AB)+CD") == True
    assert validate_custom("ABABABCD", "(AB)+CD") == True
    assert validate_custom("ACD", "(AB)+CD") == False
    assert validate_custom("AAAAA", "A+") == True

    print("Custom parser tests passed ✅")

run_tests()
