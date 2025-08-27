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
        _SRC = "import bisect\nimport collections\n\n\ndef solve(inp, *args):\n    n, x = list(map(int, inp.split(\" \", 1)))\n    travels_by_len = collections.defaultdict(list)\n    travels_by_len_processed = {}\n    for travel in args:\n        l, r, cost = list(map(int, travel.split(\" \", 2)))\n        travels_by_len[r - l + 1].append((l, r, cost))\n    for travel_len, travels in list(travels_by_len.items()):\n        travels.sort()\n        travels_processed = [(travels[-1][0], travels[-1][2])]\n        for i in range(len(travels) - 2, -1, -1):\n            prev_travel = travels_processed[-1]\n            l, r, c = travels[i]\n            travels_processed.append((l, min(c, prev_travel[1])))\n        travels_by_len_processed[travel_len] = travels_processed[::-1]\n\n    best_price = float(\"inf\")\n    for first_travel_len, first_travels in list(travels_by_len.items()):\n        second_travel_len = x - first_travel_len\n        second_travels_processed = travels_by_len_processed.get(second_travel_len, [])\n        for first_travel in first_travels:\n            l1, r1, c1 = first_travel\n            # now we look for cheapest travels which have l2 > r1\n            idx = bisect.bisect_right(second_travels_processed, (r1, float(\"inf\")))\n            if 0 <= idx < len(second_travels_processed):\n                best_price = min(best_price, c1 + second_travels_processed[idx][1])\n    return -1 if best_price == float(\"inf\") else best_price\n\n\ndef __starting_point():\n    inp = input()\n    n, x = list(map(int, inp.split(\" \", 1)))\n    print(solve(inp, *(input() for i in range(n))))\n\n__starting_point()"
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
