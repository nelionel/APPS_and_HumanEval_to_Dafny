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
        _SRC = "3\n\nimport array\nfrom fractions import Fraction\nimport functools\nimport itertools\nimport math\nimport os\nimport sys\n\n\ndef main():\n    H = [read_ints() for _ in range(10)]\n    print(solve(H))\n\n\ndef pos_idx(x, y):\n    i = y * 10\n    if y % 2 == 0:\n        i += x\n    else:\n        i += 9 - x\n    return i\n\n\ndef idx_pos(i):\n    y = i // 10\n    if y % 2 == 0:\n        x = i % 10\n    else:\n        x = 9 - i % 10\n    return x, y\n\n\ndef solve(H):\n    dp = [0] * 100\n    for i in range(1, 100):\n        e = 0\n        for d in range(1, 7):\n            j = i - d\n            if j < 0:\n                rem = 7 - d\n                e += rem / 6\n                e *= 6 / (6 - rem)\n                break\n            x, y = idx_pos(j)\n            if H[y][x] != 0:\n                dy = y - H[y][x]\n                k = pos_idx(x, dy)\n                assert idx_pos(k) == (x, dy)\n                e += (min(dp[j], dp[k]) + 1) / 6\n            else:\n                e += (dp[j] + 1) / 6\n        dp[i] = e\n    return dp[99]\n\n\n###############################################################################\n# AUXILIARY FUNCTIONS\n\nDEBUG = 'DEBUG' in os.environ\n\n\ndef inp():\n    return sys.stdin.readline().rstrip()\n\n\ndef read_int():\n    return int(inp())\n\n\ndef read_ints():\n    return [int(e) for e in inp().split()]\n\n\ndef dprint(*value, sep=' ', end='\\n'):\n    if DEBUG:\n        print(*value, sep=sep, end=end)\n\n\ndef __starting_point():\n    main()\n\n__starting_point()"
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
