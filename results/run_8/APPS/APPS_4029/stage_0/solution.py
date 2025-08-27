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
        _SRC = "import sys\nimport queue\n\nINFINITY = 10**10\n\ndef main():\n    n = input()\n    print(solve(n))\n\n\ndef solve(n):\n    if int(n) < 1000:\n        return brute(n)\n        \n    forward = min([calc(str(n), last_digits) for last_digits in [\"00\", \"25\", \"50\", \"75\"]])\n    reverse = min([calc(str(n), last_digits) + 1 for last_digits in [\"52\", \"05\", \"57\"]])\n    res = min(forward, reverse)\n    \n    if res >= INFINITY:\n        res = -1\n    \n    return res\n\n\ndef calc(n, last_digits):\n    if not last_digits:\n        return 0\n    \n    idx = n.rfind(last_digits[-1])\n    if idx == -1:\n        return INFINITY\n    \n    res = len(n) - idx - 1\n    n = n[:idx] + n[(idx+1):]\n    last_digits = last_digits[:-1]\n    \n    extra = 0\n    if n and n[0] == '0':\n        idx = len(n)\n        for digit in \"123456789\":\n            if n.find(digit) != -1:\n                idx = min(idx, n.find(digit))\n        \n        if idx == len(n):\n            return idx\n        \n        n = swap(n, 0, idx)\n        extra = idx\n    \n    return res + calc(n, last_digits) + extra\n\n\ndef brute(n):\n    q = queue.Queue()\n    dis = dict()\n    \n    q.put(str(n))\n    dis[str(n)] = 0\n    \n    while not q.empty():\n        s = q.get()\n        if int(s) % 25 == 0:\n            return dis[s]\n        \n        for i in range(1, len(s)):\n            j = i - 1\n            t = swap(s, i, j)\n            \n            if t not in dis and t[0] != '0':\n                dis[t] = dis[s] + 1\n                q.put(t)\n    \n    return -1\n\n\ndef swap(s, i, j):\n    chars = list(s)\n    chars[i], chars[j] = chars[j], chars[i]\n    return \"\".join(char for char in chars)\n\n\ndef __starting_point():\n    main()\n\n__starting_point()"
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
