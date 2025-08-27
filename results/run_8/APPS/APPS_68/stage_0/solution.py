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
        _SRC = "def doable(n,x,y,m, prefixLR, prefixUD):\n\tfor i in range(n-m+1):\n\t\tj = i + m - 1\n\t\tdx = prefixLR[i] + prefixLR[-1] - prefixLR[j+1]\n\t\tdy = prefixUD[i] + prefixUD[-1] - prefixUD[j+1]\n\t\tif abs(x - dx) + abs(y - dy) <= m:\n\t\t\treturn True\n\treturn False\n\ndef main():\n\tn = int(input())\n\ts = list(input().strip())\n\tx,y = map(int, input().strip().split())\n\n\tk = abs(x) + abs(y)\n\tif k > n or k % 2 != n % 2:\n\t\tprint(-1)\n\t\treturn\n\n\tprefixLR = [0] * (n + 1)\n\tprefixUD = [0] * (n + 1)\n\n\tfor i in range(n):\n\t\tprefixLR[i+1] = prefixLR[i]\n\t\tprefixUD[i+1] = prefixUD[i]\n\t\tif s[i] == 'L':\n\t\t\tprefixLR[i+1] -= 1\n\t\telif s[i] == 'R':\n\t\t\tprefixLR[i+1] += 1\n\t\telif s[i] == 'D':\n\t\t\tprefixUD[i+1] -= 1\n\t\telse:\n\t\t\tprefixUD[i+1] += 1\n\n\tleft = 0\n\tright = n\n\n\twhile left < right:\n\t\tmid = left + (right - left) // 2\n\t\tif doable(n,x,y,mid, prefixLR, prefixUD):\n\t\t\tright = mid\n\t\telse:\n\t\t\tleft = mid + 1\n\n\tprint(left)\n\t\ndef __starting_point():\n\tmain()\n__starting_point()"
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
