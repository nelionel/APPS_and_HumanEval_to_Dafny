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
        _SRC = "# -*- coding: UTF-8 -*-\n\nMAX_NUM = 2000000\n\nprime_str = ('2      3      5      7     11     13     17     19     23     29 '\n        +   '31     37     41     43     47     53     59     61     67     71 '\n        +   '73     79     83     89     97    101    103    107    109    113 '\n        +  '127    131    137    139    149    151    157    163    167    173 '\n        +  '179    181    191    193    197    199    211    223    227    229 '\n        +  '233    239    241    251    257    263    269    271    277    281 '\n        +  '283    293    307    311    313    317 '\n)\nprime_list = [int(p) for p in prime_str.split()]\nused = [False] * MAX_NUM\n\nn = int(input())\na = list(map(int, input().split()))\n\n\ndef record(x):\n    t = []\n    for p in prime_list:\n        if x % p == 0:\n            while x % p == 0:\n                x = x // p\n            t.append(p)\n            if x == 1:\n                break\n    if x != 1:\n        t.append(x)\n\n    for ti in t:\n        for i in range(ti, MAX_NUM, ti):\n            used[i] = True\n\n\nb = []\nfor ai in a:\n    if not used[ai]:\n        b.append(ai)\n        record(ai)\n    else:\n        tmp = ai + 1\n        while used[tmp]:\n            tmp += 1\n        b.append(tmp)\n        record(tmp)\n        break\n\ntmp = 2\nwhile len(b) < len(a):\n    while used[tmp]:\n        tmp += 1\n    b.append(tmp)\n    record(tmp)\n\nprint(' '.join(str(x) for x in b))\n"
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
