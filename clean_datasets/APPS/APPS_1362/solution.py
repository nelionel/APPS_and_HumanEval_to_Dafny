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
        _SRC = "n, p, m = input().split()\nn = int(n)\np = int(p)\nm = int(m)\n\nans = 0\ncurb = 0\ncurd = 1\nfor i in range(0, n):\n    #print(curb)\n    tday, tplus = input().split()\n    tday = int(tday)\n    tplus = int(tplus)\n    if curb < 0:\n        ans += (tday - curd)\n        curb -= p * (tday - curd)\n    elif curb - p * (tday - curd) < 0:\n        curb -= p * (tday - curd)\n        x = -curb\n        xx = x // p\n        if xx * p < x:\n            xx += 1\n        x = xx\n        ans += x\n    else:\n        curb -= p * (tday - curd)\n    curd = tday\n    #print(curb)\n    curb += tplus\n\ntday = m + 1\nif curb < 0:\n    ans += (tday - curd)\n    curb -= p * (tday - curd)\nelif curb - p * (tday - curd) < 0:\n    curb -= p * (tday - curd)\n    x = -curb\n    xx = x // p\n    if xx * p < x:\n        xx += 1\n    x = xx\n    ans += x\n\nprint(ans)"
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
