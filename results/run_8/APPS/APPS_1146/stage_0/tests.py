import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 4\n2 1 4\n3 1 3 1\n1 2\n') == 'YES\n'
    assert solve('3 3\n1 1\n1 2\n1 1\n') == 'NO\n'
    assert solve('3 4\n1 1\n1 2\n1 3\n') == 'NO\n'
    assert solve('1 5\n5 1 2 3 4 5\n') == 'YES\n'
    assert solve('1 5\n5 4 4 1 2 3\n') == 'NO\n'
    assert solve('1 5\n5 1 1 1 1 5\n') == 'NO\n'
    assert solve('2 5\n4 3 1 4 2\n4 2 3 4 5\n') == 'YES\n'
    assert solve('5 7\n2 6 7\n5 1 1 1 1 1\n3 6 5 4\n0\n4 4 3 2 1\n') == 'YES\n'
    assert solve('100 100\n0\n0\n0\n1 53\n0\n0\n1 34\n1 54\n0\n1 14\n0\n1 33\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n1 82\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n1 34\n0\n0\n1 26\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n1 34\n0\n0\n0\n0\n0\n1 3\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n1 40\n0\n0\n0\n1 26\n0\n0\n0\n0\n0\n1 97\n0\n1 5\n0\n0\n0\n0\n0\n') == 'NO\n'
    assert solve('100 100\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n') == 'NO\n'
    assert solve('5 6\n3 1 2 6\n3 1 2 6\n1 1\n2 3 4\n3 1 5 6\n') == 'YES\n'
    assert solve('5 2\n1 1\n1 1\n1 1\n1 1\n1 1\n') == 'NO\n'
    assert solve('1 4\n3 1 2 3\n') == 'NO\n'
    assert solve('1 4\n3 2 3 4\n') == 'NO\n'
    assert solve('2 4\n3 2 3 4\n1 1\n') == 'YES\n'
    assert solve('2 4\n3 1 2 3\n1 4\n') == 'YES\n'
    assert solve('5 1\n0\n0\n0\n0\n0\n') == 'NO\n'
    assert solve('1 1\n0\n') == 'NO\n'
    assert solve('1 10\n10 1 2 3 4 5 6 7 8 9 10\n') == 'YES\n'
    assert solve('1 1\n1 1\n') == 'YES\n'
    print('OK')

if __name__ == '__main__':
    main()
