import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6 3 3\n') == 'YES\n2 5\n4 2\n3 4\n2 1\n4 6\n'
    assert solve('6 2 3\n') == 'NO\n'
    assert solve('10 4 3\n') == 'YES\n2 9\n2 10\n10 3\n3 1\n6 10\n8 2\n4 3\n5 6\n6 7\n'
    assert solve('8 5 3\n') == 'YES\n2 5\n7 2\n3 7\n3 1\n1 6\n8 7\n4 3\n'
    assert solve('8 3 3\n') == 'NO\n'
    assert solve('5 4 2\n') == 'YES\n5 2\n4 2\n3 4\n1 3\n'
    assert solve('5 4 3\n') == 'YES\n5 2\n4 2\n3 4\n1 3\n'
    assert solve('5 5 2\n') == 'NO\n'
    assert solve('5 5 3\n') == 'NO\n'
    assert solve('6 4 2\n') == 'NO\n'
    assert solve('6 4 3\n') == 'YES\n2 5\n4 2\n3 4\n1 3\n4 6\n'
    assert solve('6 5 2\n') == 'YES\n2 5\n4 2\n3 4\n1 3\n6 1\n'
    assert solve('6 5 3\n') == 'YES\n2 5\n4 2\n3 4\n1 3\n6 1\n'
    assert solve('7 4 2\n') == 'NO\n'
    assert solve('7 4 3\n') == 'YES\n2 5\n7 2\n3 7\n1 3\n6 7\n4 2\n'
    assert solve('7 5 2\n') == 'NO\n'
    assert solve('7 5 3\n') == 'YES\n2 5\n7 2\n3 7\n1 3\n1 6\n4 7\n'
    assert solve('1 1 1\n') == 'NO\n'
    assert solve('400000 400000 400000\n') == 'NO\n'
    assert solve('200000 100000 2\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
