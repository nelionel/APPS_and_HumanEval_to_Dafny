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
        _SRC = "n, m = map( int, input().split() )\na = list( map( int, input().split() ) )\n\ndef f( a_k ): # 2\u3067\u5272\u308a\u5207\u308c\u308b\u56de\u6570\n    count = 0\n    while a_k % 2 == 0:\n        count += 1\n        a_k = a_k // 2\n    return count\n\nb = []\nf_0 = f( a[ 0 ] )\nfor a_k in a:\n    f_k = f( a_k )\n    if f_k != f_0:\n        print( 0 )\n        return\n    b.append( a_k // pow( 2, f_k ) )\n\nimport math\ndef lcm( x, y ):\n    return x * y // math.gcd( x, y )\n\nb_lcm = 1\nfor b_k in b:\n    b_lcm = lcm( b_lcm, b_k )\n\na_lcm = b_lcm * pow( 2, f_0 )\n# print( b_lcm, f_0, b )\nprint( ( m + a_lcm // 2 ) // a_lcm )"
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
