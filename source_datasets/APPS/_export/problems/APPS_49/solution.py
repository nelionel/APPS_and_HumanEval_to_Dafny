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
        _SRC = "k = int(input())\n\nif k<=9:\n    print(k)\nelse:\n    num_arr = [9*(i+1)* 10**i for i in range(11)]\n\n    index = 0\n\n    while True:\n        if k<=num_arr[index]:\n            break\n        else:\n            k -= num_arr[index]\n            index += 1\n\n    digit = index+1\n    k += digit-1\n\n\n    num = k//digit\n    offset = k%digit\n\n    string_num = str(10**(digit-1)+ num-1)\n\n    print(string_num[offset])\n\n"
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
