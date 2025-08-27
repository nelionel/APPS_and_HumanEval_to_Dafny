import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 1\n') == '1 1\n0 0\n1 0\n0 1\n'
    assert solve('0 10\n') == '0 1\n0 10\n0 0\n0 9\n'
    assert solve('10 10\n') == '10 9\n0 0\n10 10\n1 0\n'
    assert solve('100 100\n') == '0 1\n100 100\n0 0\n99 100\n'
    assert solve('10 100\n') == '9 100\n0 0\n10 100\n1 0\n'
    assert solve('20 1000\n') == '1 0\n20 1000\n0 0\n19 1000\n'
    assert solve('1000 20\n') == '0 1\n1000 20\n0 0\n1000 19\n'
    assert solve('100 10\n') == '100 9\n0 0\n100 10\n0 1\n'
    assert solve('2 2\n') == '2 2\n0 0\n2 0\n0 2\n'
    assert solve('3 3\n') == '3 3\n0 0\n3 0\n0 3\n'
    assert solve('2 15\n') == '0 0\n2 15\n2 0\n0 15\n'
    assert solve('15 2\n') == '0 0\n15 2\n0 2\n15 0\n'
    assert solve('1000 1000\n') == '0 1\n1000 1000\n0 0\n999 1000\n'
    assert solve('1000 999\n') == '0 1\n1000 999\n0 0\n1000 998\n'
    assert solve('999 1000\n') == '1 0\n999 1000\n0 0\n998 1000\n'
    assert solve('987 567\n') == '987 566\n0 0\n987 567\n0 1\n'
    assert solve('555 555\n') == '555 554\n0 0\n555 555\n1 0\n'
    assert solve('555 1\n') == '555 1\n0 0\n555 0\n0 1\n'
    assert solve('1 4\n') == '1 4\n0 0\n0 4\n1 0\n'
    assert solve('955 956\n') == '1 0\n955 956\n0 0\n954 956\n'
    print('OK')

if __name__ == '__main__':
    main()
