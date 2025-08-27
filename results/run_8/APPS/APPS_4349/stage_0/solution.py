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
        _SRC = "import collections\n\n\ndef main():\n    from sys import stdin, stdout\n\n    def read():\n        return stdin.readline().rstrip('\\n')\n\n    def read_array(sep=None, maxsplit=-1):\n        return read().split(sep, maxsplit)\n\n    def read_int():\n        return int(read())\n\n    def read_int_array(sep=None, maxsplit=-1):\n        return [int(a) for a in read_array(sep, maxsplit)]\n\n    def write(*args, **kwargs):\n        sep = kwargs.get('sep', ' ')\n        end = kwargs.get('end', '\\n')\n        stdout.write(sep.join(str(a) for a in args) + end)\n\n    def write_array(array, **kwargs):\n        sep = kwargs.get('sep', ' ')\n        end = kwargs.get('end', '\\n')\n        stdout.write(sep.join(str(a) for a in array) + end)\n\n    def enough(days):\n        bought = []  # (type, amount)\n        bought_total = 0\n        used_from = days\n        for d in range(days, 0, -1):\n            used_from = min(d, used_from)\n            for t in offers.get(d, []):\n                if K[t] > 0:\n                    x = min(K[t], used_from)\n                    K[t] -= x\n                    bought.append((t, x))\n                    bought_total += x\n                    used_from -= x\n            if not used_from:\n                break\n        remaining_money = days - bought_total\n        ans = (total_transaction - bought_total) * 2 <= remaining_money\n        for t, a in bought:\n            K[t] += a\n        return ans\n\n    n, m = read_int_array()\n    K = read_int_array()\n    total_transaction = sum(K)\n    offers = collections.defaultdict(list)\n    for _ in range(m):\n        d, t = read_int_array()\n        offers[d].append(t-1)\n\n    low = total_transaction\n    high = low * 2\n    ans = high\n    while low <= high:\n        mid = (low + high) // 2\n        if enough(mid):\n            ans = mid\n            high = mid - 1\n        else:\n            low = mid + 1\n    write(ans)\n\n\nmain()\n"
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
