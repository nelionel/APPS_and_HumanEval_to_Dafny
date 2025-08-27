import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('12 1\n') == '3\n'
    assert solve('25 20\n') == '0\n'
    assert solve('10 9\n') == '1\n'
    assert solve('300 1000\n') == '0\n'
    assert solve('500 1000\n') == '0\n'
    assert solve('1000 2000\n') == '0\n'
    assert solve('10000 1000\n') == '8991\n'
    assert solve('1000000000000000000 1000000000000000000\n') == '0\n'
    assert solve('1000000000000000000 100000000000000000\n') == '899999999999999991\n'
    assert solve('1000000000000000000 10000000000000000\n') == '989999999999999991\n'
    assert solve('1000000000000000000 1000000000000000\n') == '998999999999999991\n'
    assert solve('1000000000000000000 100000000000000\n') == '999899999999999991\n'
    assert solve('1000000000000000000 200000000000000000\n') == '799999999999999991\n'
    assert solve('10 5\n') == '1\n'
    assert solve('20 5\n') == '11\n'
    assert solve('20 9\n') == '11\n'
    assert solve('100 9\n') == '91\n'
    assert solve('1 1\n') == '0\n'
    assert solve('130 118\n') == '1\n'
    assert solve('190 181\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
