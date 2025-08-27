import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 3\ncba\n') == 'NO\n'
    assert solve('3 4\ncba\n') == 'cbd\n'
    assert solve('4 4\nabcd\n') == 'abda\n'
    assert solve('2 2\nab\n') == 'ba\n'
    assert solve('2 2\nba\n') == 'NO\n'
    assert solve('1 2\na\n') == 'b\n'
    assert solve('1 2\nb\n') == 'NO\n'
    assert solve('1 1\na\n') == 'NO\n'
    assert solve('3 4\ncdb\n') == 'dab\n'
    assert solve('7 26\nzyxzyxz\n') == 'NO\n'
    assert solve('10 5\nabcabcabca\n') == 'abcabcabcd\n'
    assert solve('10 10\nfajegfaicb\n') == 'fajegfaicd\n'
    assert solve('1 26\no\n') == 'p\n'
    assert solve('1 2\nb\n') == 'NO\n'
    assert solve('1 26\nz\n') == 'NO\n'
    assert solve('3 3\ncab\n') == 'cba\n'
    assert solve('3 26\nyzx\n') == 'zab\n'
    assert solve('5 5\naceba\n') == 'acebc\n'
    assert solve('10 3\ncbacbacbac\n') == 'NO\n'
    assert solve('11 3\nabcabcabcab\n') == 'acbacbacbac\n'
    print('OK')

if __name__ == '__main__':
    main()
