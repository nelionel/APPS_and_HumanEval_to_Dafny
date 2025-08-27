import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 10\n-1 5 0 -5 3\n') == '0\n'
    assert solve('3 4\n-10 0 20\n') == '-1\n'
    assert solve('5 10\n-5 0 10 -11 0\n') == '2\n'
    assert solve('5 13756\n-2 -9 -10 0 10\n') == '1\n'
    assert solve('20 23036\n-1 1 -1 -1 -1 -1 1 -1 -1 0 0 1 1 0 0 1 0 0 -1 -1\n') == '1\n'
    assert solve('12 82016\n1 -2 -1 -1 -2 -1 0 -2 -1 1 -2 2\n') == '1\n'
    assert solve('7 8555\n-2 -3 -2 3 0 -2 0\n') == '1\n'
    assert solve('16 76798\n-1 11 -7 -4 0 -11 -12 3 0 -7 6 -4 8 6 5 -10\n') == '1\n'
    assert solve('20 23079\n0 1 1 -1 1 0 -1 -1 0 0 1 -1 1 1 1 0 0 1 0 1\n') == '0\n'
    assert solve('19 49926\n-2 0 2 0 0 -2 2 -1 -1 0 0 0 1 0 1 1 -2 2 2\n') == '1\n'
    assert solve('19 78701\n1 0 -1 0 -1 -1 0 1 0 -1 1 1 -1 1 0 0 -1 0 0\n') == '1\n'
    assert solve('10 7\n-9 3 -4 -22 4 -17 0 -14 3 -2\n') == '1\n'
    assert solve('9 13\n6 14 19 5 -5 6 -10 20 8\n') == '-1\n'
    assert solve('8 11\n12 -12 -9 3 -22 -21 1 3\n') == '-1\n'
    assert solve('8 26\n-4 9 -14 -11 0 7 23 -15\n') == '-1\n'
    assert solve('5 10\n-8 -24 0 -22 12\n') == '1\n'
    assert solve('10 23\n9 7 14 16 -13 -22 24 -3 -12 14\n') == '-1\n'
    assert solve('8 9\n6 -1 5 -5 -8 -7 -8 -7\n') == '-1\n'
    assert solve('3 14\n12 12 -8\n') == '-1\n'
    assert solve('9 9\n-3 2 0 -2 -7 -1 0 5 3\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
