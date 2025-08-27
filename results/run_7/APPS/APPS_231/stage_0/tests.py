import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 2\n') == '2\n'
    assert solve('8 5\n') == '3\n'
    assert solve('2 1\n') == '1\n'
    assert solve('2 2\n') == '1\n'
    assert solve('10 1\n') == '1\n'
    assert solve('10 10\n') == '1\n'
    assert solve('100000 100000\n') == '1\n'
    assert solve('100000 2\n') == '50000\n'
    assert solve('100000 3\n') == '2\n'
    assert solve('100000 99999\n') == '50000\n'
    assert solve('100 100\n') == '1\n'
    assert solve('3000 34\n') == '1484\n'
    assert solve('2000 1\n') == '1\n'
    assert solve('100000 1\n') == '1\n'
    assert solve('24842 1038\n') == '11903\n'
    assert solve('1628 274\n') == '678\n'
    assert solve('16186 337\n') == '169\n'
    assert solve('24562 2009\n') == '1005\n'
    assert solve('9456 3443\n') == '1722\n'
    assert solve('5610 332\n') == '2640\n'
    print('OK')

if __name__ == '__main__':
    main()
