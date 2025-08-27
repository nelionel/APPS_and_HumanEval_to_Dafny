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
        _SRC = "def solve(s,t):\n    hash_s = [False] * 256\n    hash_t = [False] * 256\n    arr = []\n    n = len(s)\n    for c in s:\n        hash_s[ord(c)] = True\n    for c in t:\n        hash_t[ord(c)] = True\n    for i in range(256):\n        if not hash_s[i] and hash_t[i]:\n            print(-1)\n            return\n    rev = s[::-1]\n    i,j = 0,0\n    while i < len(t):\n        flag = True\n        temp = t[i]\n        j = i + 1\n        while j < len(t):\n            temp += t[j]\n            if temp not in s and temp not in rev:\n                flag = False\n                break\n            j += 1\n        if flag:\n            x = s.find(temp)\n            if x != -1:\n                arr.append((x + 1,x + len(temp)))\n                # print('1',x + 1,x + len(temp))\n            else:\n                y = rev.find(temp)\n                arr.append((n - y,n - y - len(temp) + 1))\n                # print('2',n - y,n - y - len(temp) + 1)\n        else:\n            x = s.find(temp[:-1])\n            if x != -1:\n                arr.append((x + 1,x + len(temp) - 1))\n                # print('3',x + 1,x + len(temp) - 1)\n            else:\n                x = rev.find(temp[:-1])\n                arr.append((n - x,n - x - len(temp) + 2))\n                # print('4',n - x,n - x - len(temp) + 2)\n        i = j\n    print(len(arr))\n    for x,y in arr:\n        print(x,y)\n\ns = input()\nt = input()\n\nsolve(s,t)\n"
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
