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
        _SRC = "import sys\n\ninput = sys.stdin.readline\n\n############ ---- Input Functions ---- ############\ndef inp():\n    return (int(input()))\ndef instr():\n    return (str(input()))\ndef inlt():\n    return (list(map(int, input().split())))\ndef insr():\n    s = input()\n    return(list(map(int, list(s[:len(s) - 1]))))\n# def insr():\n#     s = input()\n#     return list(s[:len(s) - 1])\ndef invr():\n    return (list(map(int, input().split())))\n\n\nfrom collections import Counter\n\ndef check(cities, stations, k, allow):\n    # cities = cities.copy()\n    n = len(cities)\n    k = min(cities[0], k)\n    last_st = stations[-1] - k\n    c_i = cities[0] - k\n    for i in range(n - 1):\n        d = stations[i] - (c_i + cities[i + 1])\n        if d > 0:\n            # cities[i + 1] = 0\n            c_i = 0\n            allow -= d\n            if allow < 0:\n                return 1\n        elif stations[i] < c_i:\n            return -1\n        else:\n            c_i = cities[i + 1] - (stations[i] - c_i)\n    if c_i > last_st:\n        return -1\n    return 0\n\n\ndef bin_search(cities, stations, allow, l, r):\n    while l <= r:\n        mid = l + (r - l) // 2\n        res = check(cities, stations, mid, allow)\n        if res == 0:\n            return mid\n        elif res == -1:\n            l = mid + 1\n        else:\n            r = mid - 1\n    return -1\n\n\ndef main():\n    t = inp()\n    for _ in range(t):\n        n = inp()\n        cities = inlt()\n        stations = inlt()\n        allow = sum(stations) - sum(cities)\n        if allow < 0:\n            print('NO')\n        else:\n            res = bin_search(cities, stations, allow, 0, stations[-1] + 1)\n            if res == -1:\n                print('NO')\n            else:\n                print('YES')\n\n\ndef __starting_point():\n    main()\n\n__starting_point()"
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
