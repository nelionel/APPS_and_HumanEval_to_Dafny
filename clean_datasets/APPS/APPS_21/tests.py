import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n4 5 1 3 2\n') == '3\n'
    assert solve('7\n1 6 5 3 4 7 2\n') == '6\n'
    assert solve('6\n6 5 4 3 2 1\n') == '5\n'
    assert solve('2\n1 2\n') == '1\n'
    assert solve('2\n2 1\n') == '1\n'
    assert solve('3\n2 3 1\n') == '2\n'
    assert solve('4\n4 1 3 2\n') == '3\n'
    assert solve('5\n1 4 5 2 3\n') == '4\n'
    assert solve('6\n4 6 3 5 2 1\n') == '5\n'
    assert solve('7\n1 5 3 6 2 4 7\n') == '6\n'
    assert solve('100\n76 70 67 54 40 1 48 63 64 36 42 90 99 27 47 17 93 7 13 84 16 57 74 5 83 61 19 56 52 92 38 91 82 79 34 66 71 28 37 98 35 94 77 53 73 10 26 80 15 32 8 81 3 95 44 46 72 6 33 11 21 85 4 30 24 51 49 96 87 55 14 31 12 60 45 9 29 22 58 18 88 2 50 59 20 86 23 41 100 39 62 68 69 97 78 43 25 89 65 75\n') == '94\n'
    assert solve('8\n4 5 3 8 6 7 1 2\n') == '6\n'
    assert solve('9\n6 8 5 3 4 7 9 2 1\n') == '8\n'
    assert solve('10\n8 7 10 1 2 3 4 6 5 9\n') == '7\n'
    assert solve('11\n5 4 6 9 10 11 7 3 1 2 8\n') == '8\n'
    assert solve('12\n3 6 7 8 9 10 12 5 4 2 11 1\n') == '11\n'
    assert solve('13\n8 4 3 7 5 11 9 1 10 2 13 12 6\n') == '10\n'
    assert solve('14\n6 10 13 9 7 1 12 14 3 2 5 4 11 8\n') == '8\n'
    assert solve('15\n3 14 13 12 7 2 4 11 15 1 8 6 5 10 9\n') == '9\n'
    assert solve('16\n11 6 9 8 7 14 12 13 10 15 2 5 3 1 4 16\n') == '15\n'
    print('OK')

if __name__ == '__main__':
    main()
