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
        _SRC = "n = int(input())\n\ns = list(input())\n\nc = {c: s.count(c) for c in '012'}\n\ni = 0\n\nwhile c['0'] < n // 3 and i < n:  # maybe redundant i < n\n\tif s[i] != '0' and c[s[i]] > n // 3:\n\t\tc[s[i]] -= 1\n\t\tc['0'] += 1\n\t\ts[i] = '0'\n\t\n\ti += 1\n\ni = 0  # maybe redundant\n\nwhile c['1'] < n // 3 and i < n:\n\tif s[i] == '2' and c[s[i]] > n // 3:\n\t\tc[s[i]] -= 1\n\t\tc['1'] += 1\n\t\ts[i] = '1'\n\t\n\ti += 1\n\ni = n - 1\n\nwhile c['2'] < n // 3 and i > 0:  # maybe redundant i > 0\n\tif s[i] != '2' and c[s[i]] > n // 3:\n\t\tc[s[i]] -= 1\n\t\tc['2'] += 1\n\t\ts[i] = '2'\n\t\n\ti -= 1\n\ni = n - 1  # maybe redundant\n\nwhile c['1'] < n // 3 and i > 0:  # maybe redundant i > 0\n\tif s[i] != '1' and c[s[i]] > n // 3:\n\t\tc[s[i]] -= 1\n\t\tc['1'] += 1\n\t\ts[i] = '1'\n\t\n\ti -= 1\n\nprint(''.join(s))\n"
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
