import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n4 0 3 1 2\n') == '3 2\n'
    assert solve('5\n1 2 3 4 0\n') == '3 4\n'
    assert solve('5\n1 3 4 0 2\n') == '4 5\n'
    assert solve('10\n9 8 7 6 5 4 3 2 1 0\n') == '28 1\n'
    assert solve('5\n0 4 1 3 2\n') == '1 1\n'
    assert solve('6\n3 0 1 4 5 2\n') == '4 5\n'
    assert solve('3\n0 2 1\n') == '0 1\n'
    assert solve('3\n1 0 2\n') == '0 1\n'
    assert solve('3\n1 2 0\n') == '1 2\n'
    assert solve('3\n2 0 1\n') == '1 2\n'
    assert solve('3\n2 1 0\n') == '0 1\n'
    assert solve('7\n4 0 3 5 1 2 6\n') == '5 2\n'
    assert solve('8\n1 5 4 0 2 7 3 6\n') == '7 3\n'
    assert solve('9\n1 5 6 3 0 7 2 8 4\n') == '11 4\n'
    assert solve('10\n8 6 7 9 4 5 2 3 1 0\n') == '24 1\n'
    assert solve('11\n4 9 1 2 8 5 10 3 0 7 6\n') == '16 1\n'
    assert solve('12\n2 7 0 1 3 10 4 8 11 6 9 5\n') == '13 1\n'
    assert solve('13\n5 11 12 10 3 8 4 0 7 9 6 1 2\n') == '39 4\n'
    assert solve('100\n73 98 9 92 43 77 32 2 29 5 58 59 61 17 10 94 60 12 80 16 24 91 8 70 62 99 47 23 78 19 22 30 44 96 63 74 48 18 69 45 33 88 97 11 31 66 1 82 7 28 27 41 51 0 37 39 71 75 13 26 20 87 25 40 38 46 79 15 14 81 57 90 83 52 67 6 53 68 54 65 86 93 4 34 95 42 85 72 56 36 89 84 35 64 55 76 21 50 49 3\n') == '2137 1\n'
    assert solve('120\n60 100 55 8 106 57 43 85 103 0 6 20 88 102 53 2 116 31 119 59 86 71 99 81 50 22 74 5 80 13 95 118 49 67 17 63 10 27 61 45 101 76 87 72 113 93 92 47 42 41 35 83 97 51 77 114 69 30 91 44 1 84 107 105 16 70 108 65 64 78 25 39 89 23 40 62 117 4 98 24 104 75 58 3 79 112 11 28 109 38 21 19 37 115 9 54 32 111 46 68 90 48 34 12 96 82 29 73 110 18 26 52 36 94 66 15 14 33 7 56\n') == '3686 1\n'
    print('OK')

if __name__ == '__main__':
    main()
