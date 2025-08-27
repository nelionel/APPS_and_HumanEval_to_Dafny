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
        _SRC = "def main():\n    (b1, q, l, m) = list(map(int, input().split()))\n    a = set(map(int, input().split()))\n    if abs(b1) > l:\n        print(0)\n    else:\n        if b1 == 0:\n            if 0 in a:\n                print(0)\n            else:\n                print(\"inf\")\n        elif q == 0:\n            if 0 not in a:\n                print(\"inf\")\n            elif b1 in a:\n                print(0)\n            else:\n                print(1)\n        elif q == 1:\n            if b1 in a:\n                print(0)\n            else:\n                print(\"inf\")\n        elif q == -1:\n            if (b1 in a) and ((-b1) in a):\n                print(0)\n            else:\n                print(\"inf\")\n        else:\n            ans = 0\n            b = b1\n            for i in range(100):\n                if b in a:\n                    b *= q\n                    if abs(b) > l:\n                        break\n                    continue\n                ans += 1\n                b *= q\n                if abs(b) > l:\n                    break\n            print(ans)\n\ndef __starting_point():\n    main()\n\n__starting_point()"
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
