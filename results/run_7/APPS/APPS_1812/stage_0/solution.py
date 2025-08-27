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
        _SRC = "def dlog(x, n):\n  bigMod = 5 ** n\n  ans = [None, 0, 1, 3, 2][x % 5]\n  val = 2 ** ans % bigMod\n  mod, phi = 5, 4\n  phiVal = 2 ** phi % bigMod\n  for i in range(2, n + 1):\n    nextMod = mod * 5\n    while val % nextMod != x % nextMod:\n      val = val * phiVal % bigMod\n      ans += phi\n    phi *= 5\n    phiVal = (phiVal *\n              phiVal % bigMod *\n              phiVal % bigMod *\n              phiVal % bigMod *\n              phiVal % bigMod)\n    mod = nextMod\n  return ans\n\ndef main():\n  inp = input()\n  n = len(inp)\n  a = int(inp)\n  for m in range(n + 1):\n    l = a * 10 ** m\n    x, mod = l, 2 ** (n + m)\n    if x % mod != 0:\n      x += mod - x % mod\n    if x % 5 == 0:\n      x += mod\n    if x < l + 10 ** m:\n      assert x % mod == 0 and x % 5 != 0\n      x = x // mod\n      mod = 5 ** (n + m)\n      print(n + m + dlog(x % mod, n + m))\n      return\n  assert False\n\ndef __starting_point():\n  cnt = int(input())\n  for i in range(cnt):\n    main()\n__starting_point()"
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
