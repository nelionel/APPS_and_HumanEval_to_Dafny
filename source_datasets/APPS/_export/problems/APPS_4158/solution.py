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
        _SRC = "def is_power2(num):\n\treturn ((num & (num - 1)) == 0)\n\n\ndef maybeAdd(dot, peers):\n    for peer in peers:\n        if not is_power2(abs(dot - peer)):\n            return False\n    peers.append(dot)\n\nn = int(input())\ndots = list(map(int, input().split()))\nm = min(dots)\nM = max(dots)\n\nl = {}\nfor dot in dots:\n    l[dot] = True\n\nans = []\natt = []\n\nfor dot in dots:\n    att = [dot]\n    maxpow = max(abs(dot - m), abs(dot - M)).bit_length()\n\n    diff = 1\n    for pow in range(maxpow):\n        if dot - diff in l:\n            maybeAdd(dot - diff, att)\n        if dot + diff in l:\n            maybeAdd(dot + diff, att)\n        diff *= 2\n\n    if len(att) > len(ans):\n        ans = att\n\nprint(len(ans))\nprint(*ans)\n"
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
