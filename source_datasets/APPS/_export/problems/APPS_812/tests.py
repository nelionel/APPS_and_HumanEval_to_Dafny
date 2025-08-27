import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n2 6 8 7 4\n') == '4'
    assert solve('8\n1 2 3 4 5 6 7 8\n') == '1'
    assert solve('4\n1 2 4 8\n') == '-1'
    assert solve('2\n3 4\n') == '1'
    assert solve('7\n1 2 4 6 8 10 12\n') == '1'
    assert solve('7\n1 2 3 4 5 6 8\n') == '7'
    assert solve('7\n1 2 4 8 10 12 6\n') == '1'
    assert solve('7\n3 8 1 4 2 5 6\n') == '2'
    assert solve('10\n5 5 5 5 5 5 5 5 5 5\n') == '1'
    assert solve('10\n5 5 5 5 5 5 3 5 5 5\n') == '7'
    assert solve('8\n3 1 4 1 5 9 2 6\n') == '-1'
    assert solve('5\n1 10 20 50 100\n') == '-1'
    assert solve('3\n1 2 7\n') == '1'
    assert solve('4\n1 2 4 7\n') == '2'
    assert solve('9\n9 6 3 12 17 21 18 15 24\n') == '5'
    assert solve('5\n-2 -1 0 1 2\n') == '1'
    assert solve('6\n-1000000000 -500000000 -1 0 500000000 1000000000\n') == '3'
    assert solve('6\n-999999998 -999999999 -1000000000 -999999995 -999999997 -999999995\n') == '-1'
    assert solve('8\n1 -1 1 -1 1 -1 1 -1\n') == '-1'
    assert solve('5\n10 20 30 40 20\n') == '2'
    print('OK')

if __name__ == '__main__':
    main()
