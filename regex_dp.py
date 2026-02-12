from dataclasses import dataclass
from enum import Enum, auto
from functools import lru_cache
from typing import List

class Type(Enum):
    LIT = auto()
    GROUP = auto()
    DIGITS = auto()

@dataclass(frozen = True)
class Token:
    type: Type
    text: str | None
    plus: bool

def parse_tokens(pattern: str) -> List[Token]:
    tokens: List[Token] = []
    i = 0
    n = len(pattern)

    while i < n:
        c = pattern[i]

        if c == " ":
            i += 1
            continue

        if c == "(":
            j = i + 1
            buf = []

            while j < n and pattern[j] != ")":
                if not ("A" <= pattern[j] <= "Z"):
                    raise ValueError("Only A-Z allowed inside ()")
                buf.append(pattern[j])
                j += 1

            if j >= n:
                raise ValueError("Unclosed group '()")

            if not buf:
                raise ValueError("Empty group '()' not allowed")

            group = "".join(buf)

            plus = (j + 1 < n and pattern[j + 1] == '+')
            tokens.append(Token(Type.GROUP, group, plus))
            i = j + (2 if plus else 1)
            continue

        if c == "*":
            if i + 1 < n and pattern[i + 1] == "+":
                raise ValueError("'*+' not allowed")
            
            tokens.append(Token(Type.DIGITS, None, True))
            i += 1
            continue

        if 'A' <= c <= 'Z':
            plus = (i + 1 < n and pattern[i + 1] == '+')
            tokens.append(Token(Type.LIT, c, plus))
            i += 2 if plus else 1
            continue

        if c == '+':
            raise ValueError("Dangling +")
        
        raise ValueError(f"unexpected char: {c}")
    
    return tokens

def matches(s: str, pattern: str) -> bool:
    tokens = parse_tokens(pattern)
    i = 0

    for token in tokens:
        if token.type == Type.DIGITS:
            start = i
            while i < len(s) and s[i].isdigit():
                i += 1
            if i == start:
                return False
            
        elif token.type == Type.LIT:
            c = token.text
            if token.plus:
                count = 0
                while i < len(s) and s[i] == c:
                    i += 1
                    count += 1

                if count == 0:
                    return False
            else:
                if i >= len(s) or s[i] != c:
                    return False
                i += 1

        else:
            g = token.text
            L = len(g)
            if token.plus:
                count = 0
                while i + L <= len(s) and s[i: i + L] == g:
                    i += L
                    count += 1
                if count == 0:
                    return False
            else:
                if i + L > len(s) or s[i: i + L] != g:
                    return False
                i += L

    return i == len(s)

def matches_dp(s, pattern) -> bool:
    tokens = parse_tokens(pattern)
    n = len(s)

    @lru_cache(None)
    def dfs(token_index, i) -> bool:
        if token_index == len(tokens):
            return i == n
        
        token = tokens[token_index]

        if token.type == Type.DIGITS:
            if i >= n or not s[i].isdigit():
                return False
            j = i
            while j < n and s[j].isdigit():
                j += 1

            for k in range(i + 1, j + 1):
                if dfs(token_index + 1, k):
                    return True
            
            return False
        
        if token.type == Type.LIT:
            c = token.text

            if not token.plus:
                return i < n and s[i] == c and dfs(token_index + 1, i + 1)
            
            j = i

            while j < n and s[j] == c:
                j += 1

            for k in range(i + 1, j + 1):
                if dfs(token_index + 1, k):
                    return True
            
            return False
            
        if token.type == Type.GROUP:
            g = token.text
            length = len(g)

            def starts_at(pos) -> bool:
                return pos + length <= n and s[pos: pos + length] == g
            
            if not token.plus:
                return starts_at(i) and dfs(token_index + 1, i + length)
            
            if not starts_at(i):
                return False
            
            j = i
            while starts_at(j):
                j +=length

            for k in range(i + length, j + 1, length):
                if dfs(token_index + 1, k):
                    return True
            
            return False
               
    return dfs(0, 0)

assert matches("ABABCC123D", "(AB)+C+*D")
assert matches("AAAB12D", "A+B*D")
assert not matches("ABABCD", "(AB)+C*D")     # missing digits
assert matches("AB123D", "AB*D")         # * matches "123"
