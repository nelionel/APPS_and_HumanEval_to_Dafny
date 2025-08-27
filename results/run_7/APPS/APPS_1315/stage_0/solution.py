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
        _SRC = "import sys\nclass Person:\n    def __init__(self, dollars, index):\n        self.dollars = dollars\n        self.index = index\n\ndef solve():\n    n = int(input())\n    given = list(map(int, input().split()))\n    people = list()\n    for i in range(n):\n        people.append(Person(given[i], i))\n    people.sort(key = lambda p: p.dollars + p.index)\n    res = [0] * n\n    for i in range(n):\n        res[i] = people[i].dollars + people[i].index - i\n    for i in range(n - 1):\n        if res[i] > res[i+1]:\n            return \":(\"\n    return ' '.join(map(str, res))\n\n    \ndef run():\n    if sys.hexversion == 50594544 : sys.stdin = open(\"test.txt\")\n    print(solve())\n\nrun()"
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
