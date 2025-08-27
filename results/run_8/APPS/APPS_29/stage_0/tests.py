import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('000000\n') == '0\n'
    assert solve('123456\n') == '2\n'
    assert solve('111000\n') == '1\n'
    assert solve('120111\n') == '0\n'
    assert solve('999999\n') == '0\n'
    assert solve('199880\n') == '1\n'
    assert solve('899889\n') == '1\n'
    assert solve('899888\n') == '1\n'
    assert solve('505777\n') == '2\n'
    assert solve('999000\n') == '3\n'
    assert solve('989010\n') == '3\n'
    assert solve('651894\n') == '1\n'
    assert solve('858022\n') == '2\n'
    assert solve('103452\n') == '1\n'
    assert solve('999801\n') == '2\n'
    assert solve('999990\n') == '1\n'
    assert solve('697742\n') == '1\n'
    assert solve('242367\n') == '2\n'
    assert solve('099999\n') == '1\n'
    assert solve('198999\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
