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
        _SRC = "n = int(input())\nfirst = {}\nsecond = set()\ns1 = [0] * n\nans = [0] * n\nfor i in range(n):\n    a, b = input().split()\n    a = a[:3]\n    b = b[0]\n    s1[i] = b\n    if a in first.keys():\n        first[a].append(i)\n    else:\n        first[a] = [i]\n        ans[i] = a\nF = True\nfor name in first.keys():\n    if not F:\n        break\n    if len(first[name]) > 1:\n        for i in first[name]:\n            c = name[:2] + s1[i]\n            if c in second:\n                F = False\n                break\n            else:\n                second.add(c)\n                ans[i] = c\n        first[name] = 0\n\ndef process(name):\n    nonlocal F\n    if F == False:\n        return\n    if first[name] != 0 and name in second:\n        t = first[name][0]\n        c = name[:2] + s1[t]\n        if c in second:\n            F = False\n            return\n        else:\n            second.add(c)\n            ans[t] = c\n            first[name] = 0\n            if c in first.keys() and first[c] != 0:\n                process(c)\n                \n\n\nfor name in first.keys():\n    process(name)\n                \n\nif F:\n    print('YES')\n    for i in range(n):\n        print(ans[i])\nelse:\n    print('NO')"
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
