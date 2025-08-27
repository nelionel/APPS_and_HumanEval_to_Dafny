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
        _SRC = "input()\ndictionary = {}\nfor element in map(int, input().split()):\n    if element not in dictionary: dictionary[element] = 1\n    else: dictionary[element] += 1\n\nanswer = []\nfor number in sorted(dictionary.keys(), reverse=True):\n    while dictionary[number] > 0:\n        answer.append(number)\n        for key in answer:\n            num = number\n            while num: key, num = num, key%num\n            dictionary[key] -= 2\n        dictionary[number] += 1\n\nprint(' '.join(map(str, answer)))"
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
