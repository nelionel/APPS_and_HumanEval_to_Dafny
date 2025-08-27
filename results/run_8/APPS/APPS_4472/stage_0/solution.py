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
        _SRC = "from math import ceil\n\nn = int(input())\n\nword1 = input()\nword2 = input()\n\ncombined = []\nfor i in range(ceil(n / 2)):\n    if i > n / 2 - 1:\n        combined.append([word1[i], word2[i]])\n    else:\n        combined.append([word1[i], word1[- i - 1], word2[i], word2[- i - 1]])\n\ncount = 0\nfor l in combined:\n    s = set(l)\n    if len(s) == 4:\n        count += 2\n    elif len(s) == 3:\n        count += 1\n        if l[0] == l[1]:\n            count += 1\n    elif len(s) == 2:\n        counter = 0\n        first_letter = l[0]\n        for letter in l:\n            if letter == first_letter:\n                counter += 1\n        if counter != 2:\n            count += 1\nprint(count)"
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
