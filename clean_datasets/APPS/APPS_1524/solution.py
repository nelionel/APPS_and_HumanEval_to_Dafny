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
        _SRC = "#! env/bin/local python3\n# -*- coding: utf-8 -*-\n\nsentence: str = input()\nn_sentence = len(sentence)\nsentence += '*'\ncounter = 0\nresults = []\n\nans = {i+1: 0 for i in range(n_sentence)}\n\nfor n in range(n_sentence):\n    counter += 1\n    if sentence[n] != sentence[n+1]:\n        results += [sentence[n], counter]\n        counter = 0\n\nindex = 0\n\nfor n in range(len(results)//2):\n\n    if results[2*n] == 'R':\n        index += int(results[2*n+1])\n        if int(results[2*n+1]) % 2 == 0:\n            evens = int(results[2*n+1]) // 2\n            odds = int(results[2*n+1]) // 2\n            ans[index] += odds\n            ans[index+1] += evens\n        else:\n            evens = (int(results[2*n+1]) - 1) // 2\n            odds = (int(results[2*n+1]) + 1) // 2\n            ans[index] += odds\n            ans[index + 1] += evens\n\n\n    if results[2*n] == 'L':\n        index += 1\n        if int(results[2 * n + 1]) % 2 == 0:\n            evens = int(results[2 * n + 1]) // 2\n            odds = int(results[2 * n + 1]) // 2\n            ans[index] += odds\n            ans[index - 1] += evens\n        else:\n            evens = (int(results[2 * n + 1]) - 1) // 2\n            odds = (int(results[2 * n + 1]) + 1) // 2\n            ans[index] += odds\n            ans[index - 1] += evens\n        index += int(results[2 * n + 1]) - 1\n\nans = ' '.join([str(c) for c in list(ans.values())])\n\nprint(ans)\n"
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
