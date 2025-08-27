import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 2\n-2 2 4\n-3 0\n') == '4\n'
    assert solve('5 3\n1 5 10 14 17\n4 11 15\n') == '3\n'
    assert solve('1 1\n-1000000000\n1000000000\n') == '2000000000\n'
    assert solve('1 1\n1000000000\n-1000000000\n') == '2000000000\n'
    assert solve('10 10\n1 1 2 2 2 4 4 6 7 9\n0 1 3 3 3 6 7 8 9 10\n') == '1\n'
    assert solve('10 10\n2 52 280 401 416 499 721 791 841 943\n246 348 447 486 507 566 568 633 953 986\n') == '244\n'
    assert solve('7 7\n1 2 3 3 4 5 6\n1 1 2 3 4 5 6\n') == '0\n'
    assert solve('1 3\n-3\n-1 -1 8\n') == '2\n'
    assert solve('1 2\n8\n-7 5\n') == '3\n'
    assert solve('2 1\n4 8\n-1\n') == '9\n'
    assert solve('1 2\n6\n-8 -8\n') == '14\n'
    assert solve('1 4\n4\n-8 0 1 7\n') == '3\n'
    assert solve('1 2\n2\n4 7\n') == '2\n'
    assert solve('2 2\n-5 2\n-7 4\n') == '2\n'
    assert solve('1 21\n3\n3 10 23 32 34 40 42 49 49 50 50 58 70 71 71 74 76 79 79 80 83\n') == '0\n'
    assert solve('1 3\n-4\n-8 -1 1\n') == '3\n'
    assert solve('4 1\n-6 -3 -1 2\n-7\n') == '9\n'
    assert solve('2 3\n-2 7\n-7 -2 5\n') == '2\n'
    assert solve('1 1\n-1\n0\n') == '1\n'
    assert solve('1 3\n0\n-4 0 5\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
