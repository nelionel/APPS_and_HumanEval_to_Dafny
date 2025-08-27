import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 15\n') == '69 96\n'
    assert solve('3 0\n') == '-1 -1\n'
    assert solve('2 1\n') == '10 10\n'
    assert solve('3 10\n') == '109 910\n'
    assert solve('100 100\n') == '1000000000000000000000000000000000000000000000000000000000000000000000000000000000000000099999999999 9999999999910000000000000000000000000000000000000000000000000000000000000000000000000000000000000000\n'
    assert solve('1 900\n') == '-1 -1\n'
    assert solve('1 9\n') == '9 9\n'
    assert solve('1 0\n') == '0 0\n'
    assert solve('1 1\n') == '1 1\n'
    assert solve('1 2\n') == '2 2\n'
    assert solve('1 8\n') == '8 8\n'
    assert solve('1 10\n') == '-1 -1\n'
    assert solve('1 11\n') == '-1 -1\n'
    assert solve('2 0\n') == '-1 -1\n'
    assert solve('2 1\n') == '10 10\n'
    assert solve('2 2\n') == '11 20\n'
    assert solve('2 8\n') == '17 80\n'
    assert solve('2 10\n') == '19 91\n'
    assert solve('2 11\n') == '29 92\n'
    assert solve('2 16\n') == '79 97\n'
    print('OK')

if __name__ == '__main__':
    main()
