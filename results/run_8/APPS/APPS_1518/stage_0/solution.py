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
        _SRC = "import bisect\n\n\ndef gen_primes(upper_bound):\n    upper_bound += 1\n    t = [0] * (upper_bound)\n    primes = [2]\n    for i in range(3, upper_bound, 2):\n        if t[i]:\n            continue\n        primes.append(i)\n        for j in range(i + i, upper_bound, i):\n            t[j] = 1\n    return primes\n\ndef main():\n    n = int(input())\n    a = list(map(int, input().split()))\n    primes = gen_primes(n + 1)\n    process = list()\n    d = [0] * n\n\n    for i in range(n):\n        d[a[i] - 1] = i\n\n    i = 0\n    while i < n:\n        if a[i] == i + 1:\n            i += 1\n            continue\n        r = d[i]\n        l = r - primes[bisect.bisect(primes, r - i + 1) - 1] + 1\n        a[l], a[r] = a[r], a[l]\n        process.append('{} {}'.format(l + 1, r + 1))\n        d[a[l] - 1] = l\n        d[a[r] - 1] = r\n\n    print(len(process))\n    print('\\n'.join(process))\n\ndef __starting_point():\n    main()\n\n__starting_point()"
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
