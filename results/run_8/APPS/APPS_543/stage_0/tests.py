import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n1 2 1 2\n') == 'YES\n'
    assert solve('3\n1 0 1\n') == 'NO\n'
    assert solve('3\n1 3 1\n') == 'NO\n'
    assert solve('3\n2 0 2\n') == 'YES\n'
    assert solve('1\n179\n') == 'NO\n'
    assert solve('10\n0 0 5 9 9 3 0 0 0 10\n') == 'YES\n'
    assert solve('3\n3 2 3\n') == 'YES\n'
    assert solve('1\n0\n') == 'YES\n'
    assert solve('2\n0 0\n') == 'YES\n'
    assert solve('10\n0 0 0 0 0 0 0 0 0 0\n') == 'YES\n'
    assert solve('1\n1\n') == 'NO\n'
    assert solve('1\n2\n') == 'YES\n'
    assert solve('1\n3\n') == 'NO\n'
    assert solve('1\n10000\n') == 'YES\n'
    assert solve('2\n10000 10000\n') == 'YES\n'
    assert solve('3\n2 2 2\n') == 'YES\n'
    assert solve('10\n3 3 3 2 2 2 2 2 2 3\n') == 'YES\n'
    assert solve('100\n2 3 2 3 3 3 3 3 3 2 2 2 2 2 2 3 2 3 3 2 3 2 3 2 2 3 3 3 3 3 2 2 2 2 3 2 3 3 2 2 3 2 3 3 3 3 2 2 3 3 3 3 3 2 3 3 3 2 2 2 2 3 2 2 2 2 3 2 2 3 2 2 2 3 2 2 3 2 2 2 3 3 3 2 2 2 2 3 2 2 3 3 3 2 2 2 2 2 3 3\n') == 'NO\n'
    assert solve('3\n0 0 1\n') == 'NO\n'
    assert solve('10\n1 0 1 1 0 1 1 0 1 0\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
