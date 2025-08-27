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
        _SRC = "def create_list(n, num_of_calls):\n    if n == 1:\n        return [1], 0\n    if n == 2:\n        return [2, 1], 2\n    if num_of_calls == 2:\n        return list(range(2, n // 2 + 2)) + [1] +\\\n               list(range(n // 2 + 2, n + 1)), 2\n\n    list1, num_of_calls1 = create_list(n // 2, num_of_calls - 2)\n    if num_of_calls1 == num_of_calls - 2:\n        return list1 + list(range(n // 2 + 1, n + 1)), num_of_calls\n\n    list2, num_of_calls2 = create_list((n + 1) // 2,\n                                       num_of_calls - num_of_calls1 - 2)\n    return list1 + [x + n // 2 for x in list2], \\\n        num_of_calls1 + num_of_calls2 + 2\n\n\ndef main():\n    n, k = [int(x) for x in input().split()]\n    if k % 2 != 1:\n        print(-1)\n        return\n\n    if k == 1:\n        print(' '.join([str(x) for x in range(1, n + 1)]))\n        return\n\n    num_list, num_of_calls = create_list(n, k - 1)\n    if num_of_calls != k - 1:\n        print(-1)\n        return\n    print(' '.join([str(x) for x in num_list]))\n\n\ndef __starting_point():\n    main()\n\n__starting_point()"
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
