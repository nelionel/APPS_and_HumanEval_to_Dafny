import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n6 1 6 6 0\n') == '2\n'
    assert solve('1\n1000000000\n') == '1\n'
    assert solve('6\n1 1 0 1 1 1\n') == '3\n'
    assert solve('5\n2 2 2 2 3\n') == '1\n'
    assert solve('6\n3 3 2 2 2 2\n') == '2\n'
    assert solve('2\n1 2\n') == '1\n'
    assert solve('69\n2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59 60 61 62 63 64 65 66 67 68 69 70\n') == '1\n'
    assert solve('3\n0 0 0\n') == '3\n'
    assert solve('6\n2 2 2 2 1 5\n') == '1\n'
    assert solve('5\n0 0 0 0 0\n') == '5\n'
    assert solve('4\n0 0 0 0\n') == '4\n'
    assert solve('1\n1\n') == '1\n'
    assert solve('11\n20 20 20 2 2 2 20 2 22 2 2\n') == '1\n'
    assert solve('6\n0 0 0 0 0 0\n') == '6\n'
    assert solve('1\n0\n') == '1\n'
    assert solve('2\n0 0\n') == '2\n'
    assert solve('17\n1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1\n') == '17\n'
    assert solve('5\n0 0 1 1 1\n') == '3\n'
    assert solve('10\n0 0 0 0 0 0 0 0 0 0\n') == '10\n'
    assert solve('15\n2 2 1 2 2 2 2 1 2 2 2 1 2 2 3\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
