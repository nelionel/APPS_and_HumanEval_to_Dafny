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
        _SRC = "#!/usr/bin/env python3\nimport sys\nfrom itertools import chain\nimport numpy as np\n\n\ndef solve(X: int):\n    if X <= 2:\n        return 2\n    flags = np.array([True for i in range(3, X + 112, 2)])\n    for i in range(len(flags)):\n        if flags[i]:\n            prime = i * 2 + 3\n            flags[i::prime] = False\n            if prime >= X:\n                return prime\n\n\n\n\ndef main():\n    X = int(input())  # type: int\n    answer = solve(X)\n    print(answer)\n\n\ndef __starting_point():\n    main()\n\n__starting_point()"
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
