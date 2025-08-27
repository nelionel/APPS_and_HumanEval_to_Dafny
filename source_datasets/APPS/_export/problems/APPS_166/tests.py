import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('8\n1 2 3 6 9 8 5 2\n') == 'YES\n1000000000 3\n'
    assert solve('6\n1 2 1 2 5 3\n') == 'NO\n'
    assert solve('2\n1 10\n') == 'YES\n1000000000 9\n'
    assert solve('3\n1 2 2\n') == 'NO\n'
    assert solve('1\n1\n') == 'YES\n1000000000 1\n'
    assert solve('1\n6\n') == 'YES\n1000000000 1\n'
    assert solve('2\n2 3\n') == 'YES\n1000000000 1\n'
    assert solve('2\n1000000000 1\n') == 'YES\n1000000000 999999999\n'
    assert solve('4\n3 2 4 2\n') == 'NO\n'
    assert solve('5\n1 2 5 4 3\n') == 'NO\n'
    assert solve('2\n1 1\n') == 'NO\n'
    assert solve('3\n1 3 4\n') == 'YES\n1000000000 2\n'
    assert solve('1\n1000000000\n') == 'YES\n1000000000 1\n'
    assert solve('6\n1 4 5 6 3 2\n') == 'YES\n1000000000 3\n'
    assert solve('8\n1 2 3 6 9 8 7 6\n') == 'NO\n'
    assert solve('9\n4 3 2 1 5 6 7 8 9\n') == 'NO\n'
    assert solve('8\n2 5 8 9 6 3 2 1\n') == 'YES\n1000000000 3\n'
    assert solve('4\n1 2 1 3\n') == 'YES\n1000000000 2\n'
    assert solve('3\n1 4 3\n') == 'NO\n'
    assert solve('5\n1 2 3 4 1\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
