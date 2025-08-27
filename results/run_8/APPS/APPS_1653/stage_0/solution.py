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
        _SRC = "# python3\nimport sys\n\n\ndef read_all_following_lines():\n    lines = sys.stdin.readlines()\n    return (tuple(map(int, line.split())) for line in lines)\n\n\nclass AbcString(object):\n    def __init__(self, string):\n        self.prefix_bc = [0]\n        self.a_strike = [0]\n\n        bc, strike = 0, 0\n        for symbol in string:\n            if symbol == 'A':\n                strike += 1\n            else:\n                strike = 0\n                bc += 1\n            self.prefix_bc.append(bc)\n            self.a_strike.append(strike)\n\n    def get_info(self, begin, end):\n        bc = self.prefix_bc[end] - self.prefix_bc[begin]\n        trailing_a = min(self.a_strike[end], end - begin)\n        return bc, trailing_a\n\n\ndef can_mutate(start, finish):\n    from_bc, from_a = start\n    to_bc, to_a = finish\n\n    if (from_bc & 1) != (to_bc & 1): return False\n    if from_bc > to_bc: return False\n    if from_a < to_a: return False\n\n    if from_bc == to_bc: return (from_a - to_a) % 3 == 0\n    if from_a == to_a: return from_bc != 0\n\n    # from_bc < to_bc\n    # from_a > to_a\n    return True\n\n\ndef main():\n    s = AbcString(input())\n    t = AbcString(input())\n    input()  # skip one line\n    requests = read_all_following_lines()\n\n    answer = \"\"\n    for (a, b, c, d) in requests:\n        can = can_mutate(s.get_info(a - 1, b), t.get_info(c - 1, d))\n        answer += \"1\" if can else \"0\"\n\n    print(answer)\n\n\nmain()\n"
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
