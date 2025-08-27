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
        _SRC = "import itertools\nimport math\nimport random\n\nimport time\ndef timer(f):\n    def tmp(*args, **kwargs):\n        t = time.time()\n        res = f(*args, **kwargs)\n        print(\"\u0412\u0440\u0435\u043c\u044f \u0432\u044b\u043f\u043e\u043b\u043d\u0435\u043d\u0438\u044f \u0444\u0443\u043d\u043a\u0446\u0438\u0438: %f\" % (time.time()-t))\n        return res\n\n    return tmp\n\ndef genArray(length, lower, upper):\n    return [random.randint(lower, upper) for i in range(length)]\n\n\nn, s = list(map(int, input().split(' ')))\narray = [list(map(int, input().split(' '))) for i in range(n)]\n\nres = -100;\nfor i in range(n):\n    if array[i][0]+array[i][1]/100 <= s:\n        sdacha = 100 - array[i][1]\n        if array[i][1]== 0:\n            sdacha = 0\n        if sdacha>res:\n            res = sdacha\n\nif res == -100:\n    print(-1)\nelse:\n    print(res)\n\n"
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
