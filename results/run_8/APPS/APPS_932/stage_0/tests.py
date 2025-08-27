import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 2\n1 0\n0 0\n') == 'NO\n'
    assert solve('2 3\n1 1 1\n1 1 1\n') == 'YES\n1 1 1\n1 1 1\n'
    assert solve('2 3\n0 1 0\n1 1 1\n') == 'YES\n0 0 0\n0 1 0\n'
    assert solve('5 5\n1 1 1 1 1\n1 0 0 0 0\n1 0 0 0 0\n1 0 0 0 0\n1 0 0 0 0\n') == 'YES\n1 0 0 0 0\n0 0 0 0 0\n0 0 0 0 0\n0 0 0 0 0\n0 0 0 0 0\n'
    assert solve('5 5\n1 1 1 0 1\n1 1 0 0 1\n0 0 1 1 1\n1 1 1 1 0\n1 0 1 1 1\n') == 'NO\n'
    assert solve('5 6\n1 0 0 0 1 1\n1 1 1 1 1 1\n1 1 1 1 1 1\n1 0 0 0 1 1\n1 0 0 0 1 1\n') == 'YES\n0 0 0 0 0 0\n1 0 0 0 1 1\n1 0 0 0 1 1\n0 0 0 0 0 0\n0 0 0 0 0 0\n'
    assert solve('5 6\n1 1 1 1 0 1\n1 1 1 1 0 1\n1 1 1 0 1 1\n1 1 0 1 1 1\n0 0 1 1 1 0\n') == 'NO\n'
    assert solve('7 10\n1 0 1 0 0 0 1 0 1 0\n1 0 1 0 0 0 1 0 1 0\n1 1 1 1 1 1 1 1 1 1\n1 0 1 0 0 0 1 0 1 0\n1 1 1 1 1 1 1 1 1 1\n1 1 1 1 1 1 1 1 1 1\n1 1 1 1 1 1 1 1 1 1\n') == 'YES\n0 0 0 0 0 0 0 0 0 0\n0 0 0 0 0 0 0 0 0 0\n1 0 1 0 0 0 1 0 1 0\n0 0 0 0 0 0 0 0 0 0\n1 0 1 0 0 0 1 0 1 0\n1 0 1 0 0 0 1 0 1 0\n1 0 1 0 0 0 1 0 1 0\n'
    assert solve('8 2\n0 1\n0 1\n1 0\n0 1\n0 1\n0 1\n0 1\n0 1\n') == 'NO\n'
    assert solve('1 1\n0\n') == 'YES\n0\n'
    assert solve('1 1\n1\n') == 'YES\n1\n'
    assert solve('3 3\n1 0 0\n1 0 0\n1 0 0\n') == 'NO\n'
    assert solve('3 2\n1 0\n1 0\n0 0\n') == 'NO\n'
    assert solve('2 2\n0 0\n0 0\n') == 'YES\n0 0\n0 0\n'
    assert solve('3 3\n0 0 0\n0 0 0\n0 0 0\n') == 'YES\n0 0 0\n0 0 0\n0 0 0\n'
    assert solve('3 2\n1 0\n1 0\n1 0\n') == 'NO\n'
    assert solve('1 2\n1 0\n') == 'NO\n'
    assert solve('3 3\n0 1 0\n0 1 0\n0 1 0\n') == 'NO\n'
    assert solve('3 3\n1 1 1\n0 0 0\n0 0 0\n') == 'NO\n'
    assert solve('3 3\n1 0 1\n0 0 1\n1 1 1\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
