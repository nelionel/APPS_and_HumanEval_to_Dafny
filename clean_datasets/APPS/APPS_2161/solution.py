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
        _SRC = "n = int(input())\n\nfriends = dict()\n\nfor _ in range(n):\n    line = input().strip().split()\n    if line[0] not in friends:\n        friends[line[0]] = set()\n    for i in range(2, len(line)):\n        friends[line[0]].add(line[i])\n\ndef order(S):\n    S2 = [(len(e),e) for e in S]\n    S2.sort()\n\n    real = set()\n\n    for i in range(len(S2)):\n        d,e = S2[i]\n        flag = True\n        for j in range(i+1, len(S2)):\n            x = S2[j][1]\n            if x[-d:] == e:\n                flag = False\n                break\n        if flag:\n            real.add(e)\n    return real\n\nprint(len(friends))\nfor f in friends:\n    nums = order(friends[f])\n    st = ' '.join(nums)\n    print(f + ' ' + str(len(nums)) + ' ' + st)\n"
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
