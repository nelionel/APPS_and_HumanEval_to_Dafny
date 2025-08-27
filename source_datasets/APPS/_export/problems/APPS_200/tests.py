import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('10 30\n2 1\n') == '1\n'
    assert solve('10 13\n1 1\n') == '0\n'
    assert solve('10 19\n1 2\n') == '-1\n'
    assert solve('1 50\n5 4\n') == '1\n'
    assert solve('1 1000\n2 1\n') == '82\n'
    assert solve('999 1000\n1 1\n') == '0\n'
    assert solve('999 1000\n1 1000\n') == '0\n'
    assert solve('1 1000\n999 1\n') == '0\n'
    assert solve('1 1000\n100 99\n') == '17\n'
    assert solve('500 509\n1 1\n') == '-1\n'
    assert solve('500 555\n6 1\n') == '1\n'
    assert solve('1 100000\n2 1\n') == '8332\n'
    assert solve('99990 100000\n1 1\n') == '-1\n'
    assert solve('90000 100000\n2 1\n') == '832\n'
    assert solve('10 100000\n1 100000\n') == '-1\n'
    assert solve('1 41\n5 6\n') == '0\n'
    assert solve('1 100000\n1 100000\n') == '-1\n'
    assert solve('1 9\n1 1\n') == '0\n'
    assert solve('8 16\n1 12\n') == '0\n'
    assert solve('14 30\n2 1\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
