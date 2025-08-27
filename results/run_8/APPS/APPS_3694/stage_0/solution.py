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
        _SRC = "n = int(input())\na = list(map(int,input().split()))\n\ndupes = 0\ndupeVal = -1\nd = set()\nfor el in a:\n    if el in d:\n        dupes += 1\n        dupeVal = el\n    else:\n        d.add(el)\n\ninPlay = True\nif dupes > 1:\n    print('cslnb')\n    inPlay = False\nelif dupes == 1:\n    if dupeVal == 0 or (dupeVal - 1) in d:\n        print('cslnb')\n        inPlay = False\n\nif inPlay:\n    finalSum = (n*(n-1))//2\n    Sum = sum(a)\n    if (Sum - finalSum) % 2 == 0:\n        print('cslnb')\n    else:\n        print('sjfnb')\n    \n"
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
