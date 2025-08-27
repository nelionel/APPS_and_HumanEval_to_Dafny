import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 5\n5 2\n') == '18\n'
    assert solve('0 1\n0 0\n') == '8\n'
    assert solve('-100 -100\n100 100\n') == '804\n'
    assert solve('-100 -100\n-100 100\n') == '406\n'
    assert solve('-100 -100\n100 -100\n') == '406\n'
    assert solve('100 -100\n-100 -100\n') == '406\n'
    assert solve('100 -100\n-100 100\n') == '804\n'
    assert solve('100 -100\n100 100\n') == '406\n'
    assert solve('-100 100\n-100 -100\n') == '406\n'
    assert solve('-100 100\n100 -100\n') == '804\n'
    assert solve('-100 100\n100 100\n') == '406\n'
    assert solve('100 100\n-100 -100\n') == '804\n'
    assert solve('100 100\n-100 100\n') == '406\n'
    assert solve('100 100\n100 -100\n') == '406\n'
    assert solve('45 -43\n45 -44\n') == '8\n'
    assert solve('76 76\n75 75\n') == '8\n'
    assert solve('-34 -56\n-35 -56\n') == '8\n'
    assert solve('56 -7\n55 -6\n') == '8\n'
    assert solve('43 -11\n43 -10\n') == '8\n'
    assert solve('1 -3\n2 -2\n') == '8\n'
    print('OK')

if __name__ == '__main__':
    main()
