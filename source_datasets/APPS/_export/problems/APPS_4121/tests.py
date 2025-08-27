import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n2 1 1 2 5\n') == 'YES\n'
    assert solve('3\n4 5 3\n') == 'YES\n'
    assert solve('2\n10 10\n') == 'YES\n'
    assert solve('3\n1 2 3\n') == 'NO\n'
    assert solve('10\n1 9 7 6 2 4 7 8 1 3\n') == 'NO\n'
    assert solve('1\n1\n') == 'YES\n'
    assert solve('1\n2\n') == 'YES\n'
    assert solve('3\n2 1 2\n') == 'NO\n'
    assert solve('2\n1 2\n') == 'NO\n'
    assert solve('5\n1 2 2 1 2\n') == 'YES\n'
    assert solve('5\n5 2 5 2 6\n') == 'NO\n'
    assert solve('4\n3 3 3 4\n') == 'NO\n'
    assert solve('3\n1 1 1\n') == 'YES\n'
    assert solve('5\n2 1 1 2 1\n') == 'YES\n'
    assert solve('2\n99999999 99999998\n') == 'NO\n'
    assert solve('5\n1 1 2 1 2\n') == 'NO\n'
    assert solve('4\n1 2 2 2\n') == 'NO\n'
    assert solve('5\n1 2 2 2 2\n') == 'YES\n'
    assert solve('6\n3 3 4 4 3 4\n') == 'NO\n'
    assert solve('5\n2 10 6 9 4\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
