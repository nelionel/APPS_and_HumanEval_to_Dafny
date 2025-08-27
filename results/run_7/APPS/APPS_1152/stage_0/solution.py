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
        _SRC = "from collections import defaultdict as dd\nimport math\nimport heapq\ndef nn():\n\treturn int(input())\n\ndef li():\n\treturn list(input())\n\ndef mi():\n\treturn list(map(int, input().split()))\n\ndef lm():\n\treturn list(map(int, input().split()))\n\nn, m=mi()\nA=[]\nfor i in range(n):\n\tA.append(lm())\n\nB=[]\nfor i in range(n):\n\tB.append(lm())\n\ndef check(A,B):\n\tfor i in range(n):\n\t\tcount=0\n\t\tfor j in range(m):\n\t\t\tcount+=abs(A[i][j]-B[i][j])\n\n\t\tif not count%2==0:\n\t\t\treturn 'No'\n\n\tfor j in range(m):\n\t\tcount=0\n\t\tfor i in range(n):\n\t\t\tcount+=abs(A[i][j]-B[i][j])\n\t\tif not count%2==0:\n\t\t\treturn 'No'\n\n\treturn 'Yes'\n\nprint(check(A,B))\n\n\n\n\n\n\n\n\n\n\n\n\n\n"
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
