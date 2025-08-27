import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 2\n') == '2 1 3 4 \n'
    assert solve('1 1\n') == '-1\n'
    assert solve('7 4\n') == '3 1 2 4 5 6 7 \n'
    assert solve('10 9\n') == '1 2 3 4 5 6 7 8 9 10 \n'
    assert solve('7 0\n') == '7 1 2 3 4 5 6 \n'
    assert solve('1 0\n') == '1 \n'
    assert solve('7 7\n') == '-1\n'
    assert solve('100000 100000\n') == '-1\n'
    assert solve('7 6\n') == '1 2 3 4 5 6 7 \n'
    assert solve('47 46\n') == '1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 \n'
    assert solve('5 0\n') == '5 1 2 3 4 \n'
    assert solve('4 2\n') == '2 1 3 4 \n'
    assert solve('4 1\n') == '3 1 2 4 \n'
    assert solve('8834 8834\n') == '-1\n'
    assert solve('14564 14564\n') == '-1\n'
    assert solve('2 1\n') == '1 2 \n'
    assert solve('4 4\n') == '-1\n'
    assert solve('5 5\n') == '-1\n'
    assert solve('2 2\n') == '-1\n'
    assert solve('4 1\n') == '3 1 2 4 \n'
    print('OK')

if __name__ == '__main__':
    main()
