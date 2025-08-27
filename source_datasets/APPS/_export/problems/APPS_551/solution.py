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
        _SRC = "def main():\n    n = int(input())\n    a = list(map(int, input().split()))\n    if a[1] - a[0] == a[2] - a[1]:\n        d = a[1] - a[0]\n        c1 = a[0]\n        c2 = 'no'\n        for i in range(3, n):\n            if i * d + c1 == a[i]:\n                pass\n            elif c2 == 'no':\n                c2 = a[i] - d * i\n            elif i * d + c2 == a[i]:\n                pass\n            else:\n                print('No')\n                return\n        if c2 == 'no':\n            print('No')\n        else:\n            print('Yes')\n        return\n    else:\n        f = True\n        d = a[1] - a[0]\n        c1 = a[0]\n        c2 = a[2] - 2 * d\n        #print(d, c1, c2)\n        for i in range(3, n):\n            if (a[i] == i * d + c1) or (a[i] == i * d + c2):\n                pass\n            else:\n                f = False\n                break\n        if f:\n            print('Yes')\n            return\n        f = True\n        d = a[2] - a[1]\n        c1 = a[1] - d\n        c2 = a[0]\n        #print(d, c1, c2)\n        for i in range(3, n):\n            if (a[i] == i * d + c1) or (a[i] == i * d + c2):\n                pass\n            else:\n                f = False\n                break\n        if f:\n            print('Yes')\n            return\n        f = True\n        d = (a[2] - a[0]) / 2\n        c1 = a[0]\n        c2 = a[1] - d\n        #print(d, c1, c2)\n        for i in range(3, n):\n            #print(a[i], i * d + c1, i * d + c2)\n            if (a[i] == i * d + c1) or (a[i] == i * d + c2):\n                pass\n            else:\n                f = False\n                break\n        if f:\n            print('Yes')\n        else:\n            print('No')\n\nmain()\n"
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
