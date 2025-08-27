import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 1\n2 3 4 1\n1 2 3 4\n') == 'NO\n'
    assert solve('4 1\n4 3 1 2\n3 4 2 1\n') == 'YES\n'
    assert solve('4 3\n4 3 1 2\n3 4 2 1\n') == 'YES\n'
    assert solve('4 2\n4 3 1 2\n2 1 4 3\n') == 'YES\n'
    assert solve('4 1\n4 3 1 2\n2 1 4 3\n') == 'NO\n'
    assert solve('4 3\n4 3 1 2\n2 1 4 3\n') == 'NO\n'
    assert solve('4 3\n2 1 4 3\n4 3 1 2\n') == 'NO\n'
    assert solve('4 1\n2 1 4 3\n2 1 4 3\n') == 'YES\n'
    assert solve('4 2\n2 1 4 3\n2 1 4 3\n') == 'NO\n'
    assert solve('4 2\n2 3 4 1\n1 2 3 4\n') == 'NO\n'
    assert solve('5 3\n2 1 4 3 5\n2 1 4 3 5\n') == 'NO\n'
    assert solve('9 10\n2 3 1 5 6 7 8 9 4\n2 3 1 4 5 6 7 8 9\n') == 'NO\n'
    assert solve('8 10\n2 3 1 5 6 7 8 4\n2 3 1 4 5 6 7 8\n') == 'YES\n'
    assert solve('8 9\n2 3 1 5 6 7 8 4\n2 3 1 4 5 6 7 8\n') == 'YES\n'
    assert solve('10 10\n2 3 1 5 6 7 8 4 10 9\n2 3 1 4 5 6 7 8 10 9\n') == 'NO\n'
    assert solve('10 9\n2 3 1 5 6 7 8 4 10 9\n2 3 1 4 5 6 7 8 10 9\n') == 'YES\n'
    assert solve('10 100\n2 3 1 5 6 7 8 4 10 9\n2 3 1 4 5 6 7 8 10 9\n') == 'NO\n'
    assert solve('10 99\n2 3 1 5 6 7 8 4 10 9\n2 3 1 4 5 6 7 8 10 9\n') == 'YES\n'
    assert solve('9 100\n2 3 1 5 6 7 8 9 4\n2 3 1 4 5 6 7 8 9\n') == 'NO\n'
    assert solve('5 99\n2 1 4 3 5\n2 1 4 3 5\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
