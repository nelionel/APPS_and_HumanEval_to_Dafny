import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 3\n-5 20 -3 0\n') == '2\n'
    assert solve('4 2\n-5 20 -3 0\n') == '4\n'
    assert solve('10 6\n2 -5 1 3 0 0 -4 -3 1 0\n') == '3\n'
    assert solve('4 4\n-5 20 -3 0\n') == '1\n'
    assert solve('4 1\n-5 20 -3 0\n') == '-1\n'
    assert solve('1 0\n-13\n') == '-1\n'
    assert solve('2 0\n-12 -13\n') == '-1\n'
    assert solve('3 1\n9 -16 -7\n') == '-1\n'
    assert solve('5 5\n-15 -10 -20 -19 -14\n') == '1\n'
    assert solve('7 3\n-2 -14 3 -17 -20 -13 -17\n') == '-1\n'
    assert solve('10 10\n-9 4 -3 16 -15 12 -12 8 -14 15\n') == '1\n'
    assert solve('30 9\n12 8 -20 0 11 -17 -11 -6 -2 -18 -19 -19 -18 -12 -17 8 10 -17 10 -9 7 1 -10 -11 -17 -2 -12 -9 -8 6\n') == '-1\n'
    assert solve('50 3\n6 20 17 19 15 17 3 17 5 16 20 18 9 19 18 18 2 -3 11 11 5 15 4 18 16 16 19 11 20 17 2 1 11 14 18 -8 13 17 19 9 9 20 19 20 19 5 12 19 6 9\n') == '4\n'
    assert solve('100 50\n-7 -3 9 2 16 -19 0 -10 3 -11 17 7 -7 -10 -14 -14 -7 -15 -15 -8 8 -18 -17 -5 -19 -15 -14 0 8 -3 -19 -13 -3 11 -3 -16 16 -16 -12 -2 -17 7 -16 -14 -10 0 -10 -18 -16 -11 -2 -12 -15 -8 -1 -11 -3 -17 -14 -6 -9 -15 -14 -11 -20 -20 -4 -20 -8 -2 0 -2 -20 17 -17 2 0 1 2 6 -5 -13 -16 -5 -11 0 16 -16 -4 -18 -18 -8 12 8 0 -12 -5 -7 -16 -15\n') == '-1\n'
    assert solve('10 10\n-3 -3 -3 -3 -3 -3 -3 -3 -3 -4\n') == '1\n'
    assert solve('10 0\n2 2 2 2 2 2 2 2 2 0\n') == '0\n'
    assert solve('10 5\n-3 3 -3 3 -3 3 -3 3 -3 3\n') == '10\n'
    assert solve('17 17\n-16 -19 10 -15 6 -11 -11 2 -17 -3 7 -5 -8 1 -20 -8 -11\n') == '1\n'
    assert solve('9 8\n12 20 0 19 20 14 7 17 12\n') == '0\n'
    assert solve('10 10\n-13 -9 -8 -20 -10 -12 -17 7 -15 -16\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
