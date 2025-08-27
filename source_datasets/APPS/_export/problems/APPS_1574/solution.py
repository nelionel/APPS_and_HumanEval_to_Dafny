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
        _SRC = "#!/usr/bin/env python3\n# -*- coding: utf-8 -*-\n# AUTHOR: haya14busa\nimport sys\nimport io\n\nfrom collections import defaultdict\nfrom itertools import combinations\n\n\ndef solve(n, m, pairs):\n    # return: minimum possible sum of their recognitions\n    assert 3 <= n <= 4000  # number of warioor\n    assert 0 <= m <= 4000  # number of pairs of warriors knowing each other\n    # for (a, b) in pairs:\n    #     assert 1 <= a < b <= n \n\n    recognitions = defaultdict(set)\n\n    for (a, b) in pairs:\n       recognitions[a].add(b)\n       recognitions[b].add(a)\n\n    minr = float('inf')\n\n    for candidate, recognition in [(c, rs) for c, rs in list(recognitions.items()) if len(rs) > 1]:\n        for c2, c3 in [(a, b) for a, b in combinations(recognition, 2)\n                                if a in recognitions[b]]:\n            sum_r = sum([len(recognitions[x]) for x in [candidate, c2, c3]])\n            minr = min([sum_r, minr])\n    if minr == float('inf'):\n        return -1\n    else:\n        return minr - 2 * 3\n\n\n\ndef getinput():\n    def getint():\n        return int(input())\n\n    def getints_line():\n        return list(map(int, input().split(' ')))\n\n    def getints(n):\n        return [getint() for _ in range(n)]\n\n    def getints_lines(n):\n        return [getints_line() for _ in range(n)]\n    n, m = getints_line()\n    return [n, m, getints_lines(m)]\n\n\ndef iosolve():\n    return str(solve(*getinput()))\n    # return 'YES' if solve(*getinput()) else 'NO' # for boolean output\n    # return '\\n'.join(map(str, solve(*getinput()))) # for multiple line output\n\n\ndef main():\n    if sys.stdin.isatty():\n        test()\n    stdin_lines = getstdin_lines()\n    sys.stdin = io.StringIO('\\n'.join(stdin_lines))\n    if stdin_lines:\n        print(iosolve())\n    else:\n        test()\n\n\ndef test():\n    IO_TEST_CASES = [\n\n        (\n            # INPUT\n            '''\\\n5 6\n1 2\n1 3\n2 3\n2 4\n3 4\n4 5\n            ''',\n            # EXPECT\n            '''\\\n2\n            '''\n        ),\n\n        (\n            # INPUT\n            '''\\\n7 4\n2 1\n3 6\n5 1\n1 7\n            ''',\n            # EXPECT\n            '''\\\n-1\n            '''\n        ),\n\n\n    ]\n\n    # List[(List[arg for solve()], expect)]\n    TEST_CASES = [\n        # ([], None),\n    ]\n\n    # You do need to see below\n    import unittest  # to save memory, import only if test required\n    import sys\n    import io\n\n    class Assert(unittest.TestCase):\n        def equal(self, a, b):\n            self.assertEqual(a, b)\n\n        def float_equal(self, actual, expect, tolerance):\n            self.assertTrue(expect - tolerance < actual < expect + tolerance)\n\n    art = Assert()\n\n    for inputs, expect in TEST_CASES:\n        art.equal(solve(*inputs), expect)\n\n    for stdin, expect in IO_TEST_CASES:\n        sys.stdin = io.StringIO(stdin.strip())\n        art.equal(iosolve(), expect.strip())\n        # art.float_equal(float(iosolve()), float(expect.strip()), 10 ** -6)\n\n\ndef getstdin_lines():\n    stdin = []\n    while 1:\n        try:\n            stdin.append(input())\n        except EOFError:\n            break\n    return stdin\n\ndef __starting_point():\n    main()\n\n__starting_point()"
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
