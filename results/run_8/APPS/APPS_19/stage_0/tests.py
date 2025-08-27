import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\n3\n0 0\n1 1\n1 2\n2\n1 0\n1000 3\n4\n10 1\n15 2\n10 2\n15 2\n1\n765 432\n2\n4 4\n4 3\n5\n0 0\n1 0\n1 0\n1 0\n1 0\n') == 'NO\nYES\nNO\nYES\nNO\nYES\n'
    assert solve('1\n2\n10 1\n11 3\n') == 'NO\n'
    assert solve('1\n2\n5 2\n8 6\n') == 'NO\n'
    assert solve('1\n2\n43 34\n44 35\n') == 'YES\n'
    assert solve('1\n2\n4 1\n5 3\n') == 'NO\n'
    assert solve('1\n2\n100 0\n101 2\n') == 'NO\n'
    assert solve('1\n3\n2 1\n4 1\n5 3\n') == 'NO\n'
    assert solve('1\n4\n0 0\n0 0\n2 1\n3 3\n') == 'NO\n'
    assert solve('1\n2\n10 1\n12 7\n') == 'NO\n'
    assert solve('1\n2\n10 3\n13 8\n') == 'NO\n'
    assert solve('1\n2\n10 0\n11 2\n') == 'NO\n'
    assert solve('1\n2\n765 432\n767 436\n') == 'NO\n'
    assert solve('1\n2\n1 0\n2 2\n') == 'NO\n'
    assert solve('1\n99\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n') == 'YES\n'
    assert solve('1\n3\n1 1\n2 1\n5 5\n') == 'NO\n'
    assert solve('1\n2\n3 1\n6 6\n') == 'NO\n'
    assert solve('1\n2\n2 1\n3 3\n') == 'NO\n'
    assert solve('1\n2\n100 1\n101 3\n') == 'NO\n'
    assert solve('1\n2\n2 0\n3 2\n') == 'NO\n'
    assert solve('1\n2\n5 0\n10 6\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
