import sys, os, math
from io import StringIO

def solve(stdin_input: str) -> str:
    _old_stdin = sys.stdin
    _old_stdout = sys.stdout
    _buf = stdin_input if isinstance(stdin_input, str) else str(stdin_input)
    if not _buf.endswith('\n'): _buf = _buf + '\n'
    sys.stdin = StringIO(_buf)
    sys.stdout = StringIO()
    try:
        _SRC = "n = int(input())\nwords = input().split()[:n]\n\np_base = 1543\np_mod = 1300199\n\ncurrent = [c for c in words[0]]\nfor word in words[1:]:\n    cur_hash = 0\n    word_hash = 0\n    cur_base = 1\n    i_matches = []\n    same_i = 0\n    biggest_match = None\n    while same_i < len(current) and same_i < len(word):\n        cur_hash *= p_base\n        cur_hash %= p_mod\n        cur_hash += ord(current[len(current) - 1 - same_i])\n        cur_hash %= p_mod\n\n        word_hash += ord(word[same_i]) * cur_base\n        word_hash %= p_mod\n\n        cur_base *= p_base\n        cur_base %= p_mod\n\n        if cur_hash == word_hash:\n            i_matches.append(same_i)\n            #biggest_match = same_i\n\n        same_i += 1\n\n\n    for match in reversed(i_matches):\n        if ''.join(word[:match + 1]) == ''.join(current[-1 - match:]):\n            biggest_match = match\n            break\n\n    if biggest_match is None:\n        current.extend(list(word))\n    else:\n        current.extend(list(word[biggest_match + 1:]))\n\n\nprint(*current, sep='')\n\n\n\n"
        _env = {'__name__': '__main__'}
        try:
            exec(compile(_SRC, '<apps_solution>', 'exec'), _env)
        except SystemExit:
            pass
        return sys.stdout.getvalue()
    except Exception:
        return sys.stdout.getvalue()
    finally:
        sys.stdin = _old_stdin
        sys.stdout = _old_stdout
