import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 4\n2 -2 3 1 2\n1 3\n4 5\n2 5\n1 3\n') == '6\n2\n1 4 \n'
    assert solve('5 4\n2 -2 3 1 4\n3 5\n3 4\n2 4\n2 5\n') == '7\n2\n2 3 \n'
    assert solve('1 0\n1000000\n') == '0\n0\n'
    assert solve('1 0\n-1\n') == '0\n0\n'
    assert solve('1 1\n-10\n1 1\n') == '0\n0\n'
    assert solve('1 2\n-7\n1 1\n1 1\n') == '0\n0\n'
    assert solve('1 5\n9\n1 1\n1 1\n1 1\n1 1\n1 1\n') == '0\n0\n'
    assert solve('1 50\n5\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n') == '0\n0\n'
    assert solve('1 100\n-4\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n') == '0\n0\n'
    assert solve('2 0\n9 0\n') == '9\n0\n\n'
    assert solve('2 1\n5 8\n1 1\n') == '4\n1\n1 \n'
    assert solve('2 2\n-4 7\n2 2\n2 2\n') == '11\n0\n\n'
    assert solve('2 5\n-1 -7\n1 2\n2 2\n2 2\n2 2\n1 1\n') == '9\n3\n2 4 3 \n'
    assert solve('2 50\n-8 -6\n2 2\n2 2\n1 2\n1 1\n2 2\n1 2\n2 2\n2 2\n1 1\n1 1\n1 1\n2 2\n2 2\n2 2\n1 1\n1 1\n1 1\n2 2\n2 2\n1 1\n2 2\n2 2\n2 2\n1 1\n1 2\n2 2\n1 1\n2 2\n1 1\n2 2\n1 2\n1 1\n2 2\n1 2\n2 2\n1 1\n1 2\n1 1\n2 2\n2 2\n2 2\n1 2\n2 2\n2 2\n2 2\n1 1\n1 1\n1 2\n2 2\n1 2\n') == '23\n25\n2 13 1 19 45 43 44 8 7 23 30 12 21 39 5 14 22 18 49 41 35 40 26 28 33 \n'
    assert solve('5 0\n0 -8 -5 -6 10\n') == '18\n0\n\n'
    assert solve('5 1\n8 -5 -4 4 -8\n1 3\n') == '16\n0\n\n'
    assert solve('5 2\n-1 -5 0 5 -1\n3 4\n2 5\n') == '10\n0\n\n'
    assert solve('5 5\n2 6 -2 1 -6\n3 5\n4 5\n4 4\n2 3\n5 5\n') == '15\n4\n5 1 3 2 \n'
    assert solve('5 50\n-5 4 -4 -1 5\n4 5\n4 5\n1 1\n1 5\n1 1\n1 1\n3 5\n4 5\n5 5\n1 1\n3 3\n1 4\n1 3\n4 5\n4 5\n5 5\n1 3\n2 3\n3 4\n5 5\n1 2\n4 4\n2 2\n1 3\n5 5\n2 5\n2 2\n3 3\n1 1\n4 4\n2 3\n3 4\n5 5\n5 5\n5 5\n4 4\n5 5\n1 4\n3 3\n3 3\n4 4\n1 1\n4 5\n2 5\n3 3\n1 1\n5 5\n3 4\n2 4\n5 5\n') == '25\n30\n36 13 21 46 38 32 30 28 41 40 42 6 29 22 27 19 31 24 48 5 12 39 10 45 49 18 17 3 11 23 \n'
    assert solve('50 0\n-7 8 -10 -6 10 -2 -2 -4 0 0 1 9 -8 -7 -6 3 2 -3 10 -5 -9 7 -4 -9 1 -3 3 -3 -1 7 -4 3 -8 6 -3 -9 9 -10 -6 -10 5 3 -3 -3 3 -5 -3 -9 -7 2\n') == '20\n0\n\n'
    print('OK')

if __name__ == '__main__':
    main()
