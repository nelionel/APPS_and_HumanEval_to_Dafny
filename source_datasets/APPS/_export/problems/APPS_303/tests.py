import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('0 0 0 6\n2 3\n') == 'YES\n'
    assert solve('1 1 3 6\n1 5\n') == 'NO\n'
    assert solve('5 4 6 -10\n1 1\n') == 'NO\n'
    assert solve('6 -3 -7 -7\n1 2\n') == 'NO\n'
    assert solve('2 -5 -8 8\n2 1\n') == 'YES\n'
    assert solve('70 -81 -17 80\n87 23\n') == 'YES\n'
    assert solve('41 366 218 -240\n3456 1234\n') == 'NO\n'
    assert solve('-61972 -39646 -42371 -24854\n573 238\n') == 'NO\n'
    assert solve('-84870 -42042 94570 98028\n8972 23345\n') == 'YES\n'
    assert solve('-58533 -50999 -1007 -59169\n8972 23345\n') == 'NO\n'
    assert solve('-100000 -100000 100000 100000\n100000 100000\n') == 'YES\n'
    assert solve('-100000 -100000 100000 100000\n1 1\n') == 'YES\n'
    assert solve('5 2 5 3\n1 1\n') == 'NO\n'
    assert solve('5 5 5 5\n5 5\n') == 'YES\n'
    assert solve('0 0 1000 1000\n1 1\n') == 'YES\n'
    assert solve('0 0 0 1\n1 1\n') == 'NO\n'
    assert solve('1 1 4 4\n2 2\n') == 'NO\n'
    assert solve('100000 100000 99999 99999\n100000 100000\n') == 'NO\n'
    assert solve('1 1 1 6\n1 5\n') == 'NO\n'
    assert solve('2 9 4 0\n2 3\n') == 'YES\n'
    print('OK')

if __name__ == '__main__':
    main()
