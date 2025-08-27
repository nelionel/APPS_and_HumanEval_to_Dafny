import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 0 2\n2 0 1\n') == 'YES\n'
    assert solve('2\n1 0\n0 1\n') == 'YES\n'
    assert solve('4\n1 2 3 0\n0 3 2 1\n') == 'NO\n'
    assert solve('9\n3 8 4 6 7 1 5 2 0\n6 4 8 5 3 1 2 0 7\n') == 'NO\n'
    assert solve('4\n2 3 1 0\n2 0 1 3\n') == 'NO\n'
    assert solve('4\n0 1 2 3\n2 0 1 3\n') == 'NO\n'
    assert solve('4\n3 0 1 2\n1 0 2 3\n') == 'YES\n'
    assert solve('3\n0 2 1\n1 2 0\n') == 'YES\n'
    assert solve('2\n0 1\n0 1\n') == 'YES\n'
    assert solve('6\n3 1 5 4 0 2\n0 4 3 5 2 1\n') == 'NO\n'
    assert solve('4\n2 0 3 1\n3 1 0 2\n') == 'YES\n'
    assert solve('5\n3 0 2 1 4\n4 3 0 1 2\n') == 'NO\n'
    assert solve('3\n2 0 1\n1 0 2\n') == 'YES\n'
    assert solve('10\n6 2 3 8 0 4 9 1 5 7\n2 3 8 4 0 9 1 5 7 6\n') == 'YES\n'
    assert solve('10\n2 4 8 3 6 1 9 0 5 7\n3 6 1 9 0 5 7 2 8 4\n') == 'NO\n'
    assert solve('10\n2 0 1 6 4 9 8 5 3 7\n6 4 9 0 5 3 7 2 1 8\n') == 'NO\n'
    assert solve('3\n0 1 2\n0 1 2\n') == 'YES\n'
    assert solve('4\n0 1 2 3\n1 0 2 3\n') == 'YES\n'
    assert solve('3\n0 1 2\n1 0 2\n') == 'YES\n'
    assert solve('5\n1 2 0 3 4\n4 0 1 2 3\n') == 'YES\n'
    print('OK')

if __name__ == '__main__':
    main()
