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
        _SRC = "# -*- coding: utf-8 -*-\n\"\"\"\nCreated on Mon Sep 28 02:20:36 2020\n\n@author: liang\n\"\"\"\nS = input()\nT = input()\n\nS = S[::-1]\nT = T[::-1]\n\nres = list()\n\nfor i in range(len(S)-len(T)+1):\n    flag = True\n    for j in range(len(T)):\n        if S[i+j] == \"?\" or S[i+j] == T[j]:\n            continue\n        else:\n            flag = False\n    if flag == True:\n        ans = \"\"\n        for k in range(len(S)):\n            if i <= k <= i + len(T)-1:\n                #print(T[k-i])\n                ans += T[k-i]\n            elif S[k] != \"?\":\n                #print(\"B\")\n                ans += S[k]\n            else:\n                #print(\"C\")\n                ans += \"a\"\n        ans = ans[::-1]\n        res.append(ans)\n\nif res:\n    res.sort()\n    print((res[0]))\nelse:\n    print(\"UNRESTORABLE\")\n#print(S)\n#print(T)\n"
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
