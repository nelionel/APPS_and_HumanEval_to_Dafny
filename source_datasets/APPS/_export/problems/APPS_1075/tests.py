import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n') == '0 1 0\n'
    assert solve('3\n') == '-1'
    assert solve('4\n') == '0 1 3 2 0\n'
    assert solve('16\n') == '0 1 2 4 9 3 6 13 10 5 11 7 15 14 12 8 0\n'
    assert solve('5\n') == '-1'
    assert solve('7\n') == '-1'
    assert solve('32\n') == '0 1 2 4 8 17 3 6 12 25 18 5 10 20 9 19 7 14 29 26 21 11 22 13 27 23 15 31 30 28 24 16 0\n'
    assert solve('255\n') == '-1'
    assert solve('99999\n') == '-1'
    assert solve('9\n') == '-1'
    assert solve('6\n') == '0 1 2 5 4 3 0\n'
    assert solve('8\n') == '0 1 2 5 3 7 6 4 0\n'
    assert solve('10\n') == '0 1 2 4 9 8 6 3 7 5 0\n'
    assert solve('12\n') == '0 1 2 4 8 5 11 10 9 7 3 6 0\n'
    assert solve('20\n') == '0 1 2 4 8 16 12 5 11 3 6 13 7 14 9 19 18 17 15 10 0\n'
    assert solve('25\n') == '-1'
    assert solve('30\n') == '0 1 2 4 8 16 3 6 12 24 19 9 18 7 14 29 28 26 23 17 5 10 21 13 27 25 20 11 22 15 0\n'
    assert solve('32\n') == '0 1 2 4 8 17 3 6 12 25 18 5 10 20 9 19 7 14 29 26 21 11 22 13 27 23 15 31 30 28 24 16 0\n'
    assert solve('45\n') == '-1'
    assert solve('50\n') == '0 1 2 4 8 16 32 14 28 6 12 24 49 48 46 42 34 18 36 22 44 39 29 9 19 38 26 3 7 15 30 10 20 40 31 13 27 5 11 23 47 45 41 33 17 35 21 43 37 25 0\n'
    print('OK')

if __name__ == '__main__':
    main()
