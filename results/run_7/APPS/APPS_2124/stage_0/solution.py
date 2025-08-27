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
        _SRC = "def pr( name , lvl , dp , u , tot ): \n    if lvl == 0:\n        print(name + ':' + tot[lvl])\n        return\n\n    pr( u[lvl][name] , lvl - 1 , dp , u , tot )\n    print(name + ':' + tot[lvl])\n\ndef solve(): \n    n = int(input())\n    users = input().split()\n    m = int(input())\n    dp = [] \n    u = []\n    tot = [] \n    for i in range( m ) : \n        dp.append( set() ) \n        u.append( {} ) \n        line = input().split(':')\n        sender = line[0]\n        tot.append( line[1] ) \n        line[1] = line[1].replace( '?' , ' ' )\n        line[1] = line[1].replace( '.' , ' ' )\n        line[1] = line[1].replace( ',' , ' ' )\n        line[1] = line[1].replace( '!' , ' ' )\n        mess = line[1].split()\n\n        if sender == '?' : \n            if i != 0:\n                for name in users:\n                    for x in dp[i-1]: \n                        if x != name and name not in mess:\n                            dp[i].add( name ) \n                            u[i][name] = x\n            else : \n                for name in users: \n                    if name not in mess:\n                        dp[i].add( name ) \n        else: \n            if i != 0: \n                for x in dp[i-1]: \n                    if x != sender: \n                        dp[i].add( sender ) \n                        u[i][sender] = x\n            else: \n                dp[i].add( sender )\n        \n        \n    if dp[m-1]: \n        pr( list(dp[m-1])[0] , m-1 , dp , u , tot )\n    else: \n        print(\"Impossible\")\n\n\nt = int(input())\nfor i in range( t ) : \n    solve()\n"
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
