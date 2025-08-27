import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7 3 2\n1 2 1\n') == 'YES\n0 1 0 2 2 0 3 \n'
    assert solve('10 1 11\n1\n') == 'YES\n0 0 0 0 0 0 0 0 0 1 \n'
    assert solve('10 1 5\n2\n') == 'YES\n0 0 0 0 1 1 0 0 0 0 \n'
    assert solve('1000 3 9\n106 118 99\n') == 'NO\n'
    assert solve('1000 20 8\n3 6 3 4 3 5 3 5 5 5 3 1 3 8 2 4 4 5 3 2\n') == 'NO\n'
    assert solve('1000 16 2\n20 13 16 13 22 10 18 21 18 20 20 16 19 9 11 22\n') == 'NO\n'
    assert solve('5 1 2\n1\n') == 'NO\n'
    assert solve('1 1 1\n1\n') == 'YES\n1 \n'
    assert solve('2 1 1\n1\n') == 'NO\n'
    assert solve('4 1 2\n1\n') == 'NO\n'
    assert solve('15 2 5\n1 1\n') == 'NO\n'
    assert solve('10 10 1\n1 1 1 1 1 1 1 1 1 1\n') == 'YES\n1 2 3 4 5 6 7 8 9 10 \n'
    assert solve('5 2 1\n1 1\n') == 'NO\n'
    assert solve('7 1 1\n6\n') == 'NO\n'
    assert solve('2 2 1\n1 1\n') == 'YES\n1 2 \n'
    assert solve('100 1 49\n100\n') == 'YES\n1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 \n'
    assert solve('10 9 1\n1 1 1 1 1 1 1 1 1\n') == 'NO\n'
    assert solve('50 4 7\n4 7 10 3\n') == 'YES\n0 0 0 0 0 0 1 1 1 1 0 0 0 0 0 0 2 2 2 2 2 2 2 0 0 0 0 0 0 3 3 3 3 3 3 3 3 3 3 0 0 0 0 0 0 4 4 4 0 0 \n'
    assert solve('10 1 5\n1\n') == 'NO\n'
    assert solve('8 1 4\n1\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
