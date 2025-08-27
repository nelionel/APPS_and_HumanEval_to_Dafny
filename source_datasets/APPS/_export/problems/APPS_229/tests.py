import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n1 3 3 2 1\n') == 'YES\n'
    assert solve('5\n1 2 3 4 5\n') == 'NO\n'
    assert solve('2\n1 2\n') == 'YES\n'
    assert solve('3\n1 2 3\n') == 'YES\n'
    assert solve('3\n1 1 1\n') == 'YES\n'
    assert solve('2\n1 1000000000\n') == 'YES\n'
    assert solve('4\n1 2 3 4\n') == 'NO\n'
    assert solve('10\n1 1 1 1 1 2 2 2 2 2\n') == 'YES\n'
    assert solve('2\n4 2\n') == 'YES\n'
    assert solve('4\n1 1 4 7\n') == 'YES\n'
    assert solve('3\n99999999 1 50000000\n') == 'YES\n'
    assert solve('1\n0\n') == 'YES\n'
    assert solve('5\n0 0 0 0 0\n') == 'YES\n'
    assert solve('4\n4 2 2 1\n') == 'NO\n'
    assert solve('3\n1 4 2\n') == 'NO\n'
    assert solve('3\n1 4 100\n') == 'NO\n'
    assert solve('3\n2 5 11\n') == 'NO\n'
    assert solve('3\n1 4 6\n') == 'NO\n'
    assert solve('3\n1 2 4\n') == 'NO\n'
    assert solve('3\n1 2 7\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
