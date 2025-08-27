import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 4 9\n1 3 1 2\n2 1 3\n4 3 6\n') == 'YES\n2 3 2 3\n'
    assert solve('3 4 10\n2 3 1 2\n2 1 3\n4 3 6\n') == 'YES\n1 3 1 3\n'
    assert solve('3 4 9\n2 3 1 2\n2 1 3\n4 3 6\n') == 'YES\n3 3 2 3\n'
    assert solve('3 4 5\n1 3 1 2\n2 1 3\n5 3 6\n') == 'NO\n'
    assert solve('3 4 9\n1 3 1 1\n2 1 3\n4 3 6\n') == 'YES\n2 3 2 3\n'
    assert solve('5 6 10\n2 4 6 5 4 3\n4 2 5 3 6\n3 2 5 3 7\n') == 'YES\n1 1 5 5 5 1\n'
    assert solve('2 2 10\n1 2\n1 2\n5 5\n') == 'YES\n1 2\n'
    assert solve('2 2 10\n1 2\n1 2\n6 5\n') == 'YES\n2 2\n'
    assert solve('5 6 13\n2 4 6 5 4 3\n4 2 5 3 6\n3 2 5 3 7\n') == 'YES\n4 1 5 5 1 4\n'
    assert solve('5 6 12\n2 4 6 5 4 3\n4 2 5 3 6\n3 2 5 3 7\n') == 'YES\n1 1 5 5 5 1\n'
    assert solve('5 6 9\n2 4 6 5 4 3\n4 2 5 3 6\n3 2 5 3 7\n') == 'YES\n2 5 5 5 5 5\n'
    assert solve('5 6 100\n2 4 7 5 4 3\n4 2 5 3 6\n3 2 5 3 7\n') == 'NO\n'
    assert solve('5 6 9\n3 4 7 5 4 3\n4 2 5 3 7\n3 2 5 3 7\n') == 'YES\n5 5 5 5 5 5\n'
    assert solve('1 1 10\n1\n1\n10\n') == 'YES\n1\n'
    assert solve('1 1 10\n2\n1\n10\n') == 'NO\n'
    assert solve('1 1 9\n1\n1\n10\n') == 'NO\n'
    assert solve('2 2 0\n1 2\n1 2\n0 0\n') == 'YES\n1 2\n'
    assert solve('2 2 10\n1 2\n1 2\n7 4\n') == 'YES\n2 2\n'
    assert solve('3 2 5\n1 2\n1 2 3\n7 4 0\n') == 'YES\n2 3\n'
    assert solve('3 2 6\n3 2\n1 2 3\n7 5 0\n') == 'YES\n3 2\n'
    print('OK')

if __name__ == '__main__':
    main()
