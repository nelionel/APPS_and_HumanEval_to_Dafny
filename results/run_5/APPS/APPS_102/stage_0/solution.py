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
        _SRC = "n = int(input())\nif n == 0:\n\tprint('zero')\nelif n == 1:\n\tprint('one')\nelif n == 2:\n\tprint('two')\nelif n == 3:\n\tprint('three')\nelif n == 4:\n\tprint('four')\nelif n == 5:\n\tprint('five')\nelif n == 6:\n\tprint('six')\nelif n == 7:\n\tprint('seven')\nelif n == 8:\n\tprint('eight')\nelif n == 9:\n\tprint('nine')\nelif n == 10:\n\tprint('ten')\nelif n == 11:\n\tprint('eleven')\nelif n == 12:\n\tprint('twelve')\nelif n == 13:\n\tprint('thirteen')\nelif n == 14:\n\tprint('fourteen')\nelif n == 15:\n\tprint('fifteen')\nelif n == 16:\n\tprint('sixteen')\nelif n == 17:\n\tprint('seventeen')\nelif n == 18:\n\tprint('eighteen')\nelif n == 19:\n\tprint('nineteen')\nelse:\n\tif n // 10 == 2:\n\t\tres = 'twenty'\n\telif n // 10 == 3:\n\t\tres = 'thirty'\n\telif n // 10 == 4:\n\t\tres = 'forty'\n\telif n // 10 == 5:\n\t\tres = 'fifty'\n\telif n // 10 == 6:\n\t\tres = 'sixty'\n\telif n // 10 == 7:\n\t\tres = 'seventy'\n\telif n // 10 == 8:\n\t\tres = 'eighty'\n\telif n // 10 == 9:\n\t\tres = 'ninety'\n\n\tif n % 10 == 1:\n\t\tres += '-one'\n\telif n % 10 == 2:\n\t\tres += '-two'\n\telif n % 10 == 3:\n\t\tres += '-three'\n\telif n % 10 == 4:\n\t\tres += '-four'\n\telif n % 10 == 5:\n\t\tres += '-five'\n\telif n % 10 == 6:\n\t\tres += '-six'\n\telif n % 10 == 7:\n\t\tres += '-seven'\n\telif n % 10 == 8:\n\t\tres += '-eight'\n\telif n % 10 == 9:\n\t\tres += '-nine'\n\n\tprint(res)"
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
