import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 2 -3\n') == 'YES\n3\n1 1\n2 2\n3 3\n'
    assert solve('8\n9 -12 3 4 -4 -10 7 3\n') == 'YES\n8\n1 1\n2 2\n3 3\n4 4\n5 5\n6 6\n7 7\n8 8\n'
    assert solve('1\n0\n') == 'NO\n'
    assert solve('4\n1 2 3 -5\n') == 'YES\n4\n1 1\n2 2\n3 3\n4 4\n'
    assert solve('6\n0 0 0 0 0 0\n') == 'NO\n'
    assert solve('7\n0 0 0 0 3 -3 0\n') == 'YES\n2\n1 5\n6 7\n'
    assert solve('5\n0 0 -4 0 0\n') == 'YES\n1\n1 5\n'
    assert solve('100\n0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -38 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0\n') == 'YES\n1\n1 100\n'
    assert solve('100\n0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0\n') == 'NO\n'
    assert solve('100\n0 0 -17 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 17 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0\n') == 'YES\n2\n1 34\n35 100\n'
    assert solve('3\n1 -3 3\n') == 'YES\n3\n1 1\n2 2\n3 3\n'
    assert solve('3\n1 0 -1\n') == 'YES\n2\n1 2\n3 3\n'
    assert solve('3\n3 0 0\n') == 'YES\n1\n1 3\n'
    assert solve('3\n0 0 0\n') == 'NO\n'
    assert solve('3\n-3 3 0\n') == 'YES\n2\n1 1\n2 3\n'
    assert solve('4\n3 -2 -1 3\n') == 'YES\n4\n1 1\n2 2\n3 3\n4 4\n'
    assert solve('4\n-1 0 1 0\n') == 'YES\n2\n1 2\n3 4\n'
    assert solve('4\n0 0 0 3\n') == 'YES\n1\n1 4\n'
    assert solve('4\n0 0 0 0\n') == 'NO\n'
    assert solve('4\n3 0 -3 0\n') == 'YES\n2\n1 2\n3 4\n'
    print('OK')

if __name__ == '__main__':
    main()
