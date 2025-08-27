import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('10 10 5 20\n') == '5'
    assert solve('2 2 0 4\n') == '-1'
    assert solve('2 2 2 1\n') == '-1'
    assert solve('98 98 97 100\n') == '1'
    assert solve('1 5 2 10\n') == '-1'
    assert solve('5 1 2 10\n') == '-1'
    assert solve('6 7 5 8\n') == '-1'
    assert solve('6 7 5 9\n') == '1'
    assert solve('6 7 5 7\n') == '-1'
    assert solve('50 50 1 100\n') == '1'
    assert solve('8 3 2 12\n') == '3'
    assert solve('10 19 6 25\n') == '2'
    assert solve('1 0 0 99\n') == '98'
    assert solve('0 1 0 98\n') == '97'
    assert solve('1 1 0 97\n') == '95'
    assert solve('1 1 1 96\n') == '95'
    assert solve('0 0 0 0\n') == '-1'
    assert solve('100 0 0 0\n') == '-1'
    assert solve('0 100 0 0\n') == '-1'
    assert solve('100 100 0 0\n') == '-1'
    print('OK')

if __name__ == '__main__':
    main()
