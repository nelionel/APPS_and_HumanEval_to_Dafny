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
        _SRC = "# TAIWAN NUMBER ONE!!!!!!!!!!!!!!!!!!!\n# TAIWAN NUMBER ONE!!!!!!!!!!!!!!!!!!!\n# TAIWAN NUMBER ONE!!!!!!!!!!!!!!!!!!!\nfrom sys import stdin, stdout\nfrom collections import defaultdict\nfrom collections import deque\nimport math\nimport copy\n \n#T = int(input())\n#N = int(input())\n#s1 = input()\n#s2 = input()\nN,K = [int(x) for x in stdin.readline().split()]\narr = [int(x) for x in stdin.readline().split()]\narr.sort()\n\nfreq = {}\n\nfor i in range(N):\n    num = arr[i]\n    if num not in freq:\n        freq[num] = []\n        \n    round = 0\n    freq[num].append(0)\n    while num!=0:\n        round += 1\n        num = num//2\n        if num not in freq:\n            freq[num] = []\n            \n        freq[num].append(round)\n\nres = 999999999999\nfor key in freq:\n    if len(freq[key])<K:\n        continue\n    else:\n        s = sum(freq[key][:K])\n        res = min(res,s)\n        \nprint(res)\n        \n"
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
