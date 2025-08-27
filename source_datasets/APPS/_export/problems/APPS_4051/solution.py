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
        _SRC = "\"\"\"\nCodeforces April Fools 2018 Problem C\n\nAuthor  : chaotic_iak\nLanguage: Python 3.5.2\n\"\"\"\n\n################################################### SOLUTION\n\ndef initialize_solution():\n    pass\n\ndef main():\n    n, = read()\n    a = read()\n    for i in range(n-1):\n        if abs(a[i] - a[i+1]) >= 2:\n            return \"NO\"\n    return \"YES\"\n\n########################################## PROBLEM CONSTANTS\n\nREAD_FROM_FILE = None\nOUTPUT_PREFIX = None\nINTERACTIVE = False\n\n#################################################### HELPERS\n\nimport sys\n\ndef read(callback=int, split=True):\n    if READ_FROM_FILE:\n        ipt = sfile.readline().strip()\n    else:\n        ipt = input().strip()\n    if INTERACTIVE and ipt == \"WRONG_ANSWER\":\n        return\n    if split:\n        return list(map(callback, ipt.split()))\n    else:\n        return callback(ipt)\n\ndef write(value, end=\"\\n\"):\n    if value is None: return\n    try:\n        if not isinstance(value, str):\n            value = \" \".join(map(str, value))\n    except:\n        pass\n    if READ_FROM_FILE:\n        tfile.write(str(value, end=end))\n    else:\n        print(value, end=end)\n    if INTERACTIVE:\n        sys.stdout.flush()\n\nsfile = None\ntfile = None\nif READ_FROM_FILE:\n    sfile = open(READ_FROM_FILE + \".in\", \"r\")\n    sfile.seek(0)\n    tfile = open(READ_FROM_FILE + \".out\", \"w\")\nif OUTPUT_PREFIX is None:\n    result = main()\n    if result is not None:\n        write(result)\nelse:\n    initialize_solution()\n    TOTAL_CASES, = read()\n    for CASE_NUMBER in range(1, TOTAL_CASES+1):\n        write(OUTPUT_PREFIX.replace(\"%d\", str(CASE_NUMBER)), end=\"\")\n        result = main()\n        if result is not None:\n            write(result)\nif sfile is not None: sfile.close()\nif tfile is not None: tfile.close()\n"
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
