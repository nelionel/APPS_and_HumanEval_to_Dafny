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
        _SRC = "k = int(input())\n\nimport queue\n\nque = queue.Queue()\n\nfor i in range(1, 10):\n    que.put(i)\n\nfor i in range(1, k + 1):\n    ans = que.get()\n    keta1 = ans % 10\n    if keta1 == 0:\n        append_list = [ans * 10, ans * 10 + 1]\n    elif keta1 == 9:\n        append_list = [ans * 10 + 8, ans * 10 + 9]\n    else:\n        append_list = [ans * 10 + keta1 - 1, ans * 10 + keta1, ans * 10 + keta1 + 1]\n    for ite in append_list:\n        que.put(ite)\nprint(ans)"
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
