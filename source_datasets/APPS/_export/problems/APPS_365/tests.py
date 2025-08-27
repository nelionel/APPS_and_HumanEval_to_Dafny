import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 4\n1 3\n') == 'NO\n'
    assert solve('3 10\n3 3 2\n') == 'YES\n'
    assert solve('2 10\n1 3\n') == 'NO\n'
    assert solve('1 1\n1\n') == 'YES\n'
    assert solve('1 10\n10\n') == 'YES\n'
    assert solve('1 10000\n10000\n') == 'YES\n'
    assert solve('10 1\n5 78 3 87 4 9 5 8 9 1235\n') == 'NO\n'
    assert solve('3 12\n3 3 3\n') == 'NO\n'
    assert solve('3 9\n2 2 2\n') == 'NO\n'
    assert solve('2 5\n1 1\n') == 'NO\n'
    assert solve('1 2\n1\n') == 'NO\n'
    assert solve('3 13\n3 3 3\n') == 'NO\n'
    assert solve('3 6\n1 1 1\n') == 'NO\n'
    assert solve('1 6\n5\n') == 'NO\n'
    assert solve('3 11\n3 3 2\n') == 'NO\n'
    assert solve('2 6\n1 3\n') == 'NO\n'
    assert solve('3 10\n2 2 2\n') == 'NO\n'
    assert solve('3 8\n2 1 1\n') == 'NO\n'
    assert solve('1 5\n2\n') == 'NO\n'
    assert solve('1 3\n1\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
