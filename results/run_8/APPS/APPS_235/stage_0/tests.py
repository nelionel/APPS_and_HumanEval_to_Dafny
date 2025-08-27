import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('68\n') == '3\n'
    assert solve('1\n') == '1\n'
    assert solve('2\n') == '1\n'
    assert solve('42\n') == '1\n'
    assert solve('43\n') == '2\n'
    assert solve('756\n') == '29\n'
    assert solve('999999972\n') == '39259423\n'
    assert solve('999999973\n') == '39259424\n'
    assert solve('1000000000000000000\n') == '39259424579862572\n'
    assert solve('6\n') == '1\n'
    assert solve('3\n') == '1\n'
    assert solve('4\n') == '1\n'
    assert solve('5\n') == '1\n'
    assert solve('66\n') == '2\n'
    assert solve('67\n') == '3\n'
    assert solve('1000\n') == '39\n'
    assert solve('10000\n') == '392\n'
    assert solve('100500\n') == '3945\n'
    assert solve('1000000\n') == '39259\n'
    assert solve('10000000\n') == '392594\n'
    print('OK')

if __name__ == '__main__':
    main()
