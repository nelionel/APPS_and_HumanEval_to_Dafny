import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 5 10 5 4\n') == '1\n'
    assert solve('12 4 12 4 1\n') == '3\n'
    assert solve('15 1 100 0 0\n') == '15\n'
    assert solve('1 1 1 0 0\n') == '1\n'
    assert solve('1000 999 1000 1000 998\n') == '2\n'
    assert solve('1000 2 2 5 1\n') == '999\n'
    assert solve('1000 1 1 1000 0\n') == '1000\n'
    assert solve('737 41 74 12 11\n') == '13\n'
    assert solve('1000 1000 1000 0 999\n') == '1\n'
    assert solve('765 12 105 5 7\n') == '17\n'
    assert solve('15 2 2 1000 0\n') == '8\n'
    assert solve('1000 1 1000 1000 0\n') == '2\n'
    assert solve('20 3 7 1 2\n') == '6\n'
    assert solve('1000 500 500 1000 499\n') == '501\n'
    assert solve('1 1000 1000 1000 0\n') == '1\n'
    assert solve('1000 2 1000 56 0\n') == '7\n'
    assert solve('1000 2 1000 802 0\n') == '3\n'
    assert solve('16 1 8 2 0\n') == '4\n'
    assert solve('20 6 10 2 2\n') == '3\n'
    assert solve('8 2 12 4 1\n') == '3\n'
    print('OK')

if __name__ == '__main__':
    main()
