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
        _SRC = "import sys; sys.setrecursionlimit(1000000)\ndef solve():\n    n, m, = rv()\n    s = list(input())\n    res = [0] * m\n    #replace dot:\n    #dot had nothing on left or right: nothing changes\n    #dot had one on left or right: -1\n    #dot had two on left or right: -2\n\n    #replace char:\n    #if had two chars on left and right: 0\n    # if had one char and one dot: +1\n    # if had two dots: +2\n    helper = list()\n    for i in range(n):\n        if s[i] == '.':\n            if i == 0:\n                helper.append(1)\n            else:\n                if s[i-1] == '.':\n                    helper[-1] += 1\n                else:\n                    helper.append(1)\n    initval = 0\n    for val in helper:\n        initval += val - 1\n    for query in range(m):\n        index, replace = input().split()\n        index = int(index) - 1\n        if (s[index] == '.' and replace == '.') or (s[index] != '.' and replace != '.'):\n            res[query] = initval\n        else:\n            sidedots = 0\n            if index > 0:\n                if s[index - 1] == '.': sidedots+=1\n            if index < n - 1:\n                if s[index + 1] == '.': sidedots+=1\n            if s[index] == '.':\n                res[query] = initval - sidedots\n                initval -= sidedots\n            else:\n                res[query] = initval + sidedots\n                initval += sidedots\n        s[index] = replace\n    print('\\n'.join(map(str, res)))\n\n\n\n\ndef rv(): return list(map(int, input().split()))\ndef rl(n): return [list(map(int, input().split())) for _ in range(n)]\nif sys.hexversion == 50594544 : sys.stdin = open(\"test.txt\")\nsolve()\n\n\n"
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
