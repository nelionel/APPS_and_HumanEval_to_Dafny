import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n3 8\n2 5 1\n4 4\n0 1 2 3\n') == 'YES\nNO\n'
    assert solve('1\n2 2\n2 4\n') == 'NO\n'
    assert solve('1\n2 3\n3 6\n') == 'NO\n'
    assert solve('1\n3 0\n0 0 0\n') == 'YES\n'
    assert solve('1\n3 2\n2 2 2\n') == 'NO\n'
    assert solve('1\n3 1\n1 1 1\n') == 'NO\n'
    assert solve('2\n4 5\n5 5 5 5\n6 3\n3 3 3 3 3 3\n') == 'NO\nNO\n'
    assert solve('1\n3 3\n0 0 0\n') == 'NO\n'
    assert solve('1\n1 1\n2\n') == 'NO\n'
    assert solve('1\n3 3\n2 2 2\n') == 'NO\n'
    assert solve('1\n3 8\n10 13 9\n') == 'NO\n'
    assert solve('1\n1 0\n1\n') == 'NO\n'
    assert solve('1\n3 8\n16 0 0\n') == 'NO\n'
    assert solve('1\n6 1\n88 9 9 9 9 9\n') == 'NO\n'
    assert solve('1\n1 1\n0\n') == 'NO\n'
    assert solve('1\n1 2\n4\n') == 'NO\n'
    assert solve('1\n3 8\n2 4 10\n') == 'NO\n'
    assert solve('1\n3 5\n5 10 15\n') == 'NO\n'
    assert solve('1\n3 2\n0 0 0\n') == 'NO\n'
    assert solve('1\n3 8\n15 8 1\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
