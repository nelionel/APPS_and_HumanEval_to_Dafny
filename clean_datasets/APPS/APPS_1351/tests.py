import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('121 130\n') == '123\n'
    assert solve('98766 100000\n') == '-1\n'
    assert solve('25610 80988\n') == '25610\n'
    assert solve('76330 80769\n') == '76340\n'
    assert solve('23452 23456\n') == '23456\n'
    assert solve('47142 47149\n') == '-1\n'
    assert solve('1 1\n') == '1\n'
    assert solve('10 10\n') == '10\n'
    assert solve('25139 86116\n') == '25139\n'
    assert solve('9878 9999\n') == '-1\n'
    assert solve('5 5\n') == '5\n'
    assert solve('8563 90197\n') == '8563\n'
    assert solve('1 100000\n') == '1\n'
    assert solve('112 112\n') == '-1\n'
    assert solve('99 101\n') == '-1\n'
    assert solve('99 1000\n') == '102\n'
    assert solve('999 1002\n') == '-1\n'
    assert solve('111 121\n') == '120\n'
    assert solve('22 22\n') == '-1\n'
    print('OK')

if __name__ == '__main__':
    main()
