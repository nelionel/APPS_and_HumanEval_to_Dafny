import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 6 2\n4 3 3\n') == 'YES\n'
    assert solve('5 1 1\n4 3 2\n') == 'NO\n'
    assert solve('1 1 100000\n4 2 99995\n') == 'NO\n'
    assert solve('1 2 3\n3 2 1\n') == 'YES\n'
    assert solve('1 8 4\n3 1 9\n') == 'NO\n'
    assert solve('6 1 2\n4 9 6\n') == 'NO\n'
    assert solve('100000 100000 100000\n100000 100000 100000\n') == 'YES\n'
    assert solve('3 2 1\n1 2 3\n') == 'NO\n'
    assert solve('99999 99998 99997\n99997 99998 99999\n') == 'NO\n'
    assert solve('1 7 9\n4 5 7\n') == 'NO\n'
    assert solve('99999 100000 100000\n100000 100000 100000\n') == 'YES\n'
    assert solve('100000 99999 100000\n100000 100000 100000\n') == 'YES\n'
    assert solve('100000 100000 99999\n100000 100000 100000\n') == 'YES\n'
    assert solve('100000 100000 100000\n99999 100000 100000\n') == 'NO\n'
    assert solve('100000 100000 100000\n100000 99999 100000\n') == 'NO\n'
    assert solve('100000 100000 100000\n100000 100000 99999\n') == 'NO\n'
    assert solve('4 6 4\n4 5 6\n') == 'NO\n'
    assert solve('6 1 9\n1 7 8\n') == 'NO\n'
    assert solve('4 10 5\n4 10 5\n') == 'YES\n'
    assert solve('10 1 7\n1 9 10\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
