import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 2 3\n') == '0 0\n'
    assert solve('3\n2 3 1\n') == '0 1\n'
    assert solve('3\n3 2 1\n') == '2 1\n'
    assert solve('2\n1 2\n') == '0 0\n'
    assert solve('2\n2 1\n') == '0 1\n'
    assert solve('10\n10 1 9 2 8 3 7 4 6 5\n') == '24 7\n'
    assert solve('108\n1 102 33 99 6 83 4 20 61 100 76 71 44 9 24 87 57 2 81 82 90 85 12 30 66 53 47 36 43 29 31 64 96 84 77 23 93 78 58 68 42 55 13 70 62 19 92 14 10 65 63 75 91 48 11 105 37 50 32 94 18 26 52 89 104 106 86 97 80 95 17 72 40 22 79 103 25 101 35 51 15 98 67 5 34 69 54 27 45 88 56 16 46 60 74 108 21 41 73 39 107 59 3 8 28 49 7 38\n') == '3428 30\n'
    assert solve('4\n1 2 3 4\n') == '0 0\n'
    assert solve('4\n1 2 4 3\n') == '2 0\n'
    assert solve('4\n1 3 2 4\n') == '2 0\n'
    assert solve('4\n1 3 4 2\n') == '2 1\n'
    assert solve('4\n1 4 2 3\n') == '4 0\n'
    assert solve('4\n1 4 3 2\n') == '4 0\n'
    assert solve('4\n2 1 3 4\n') == '2 0\n'
    assert solve('4\n2 1 4 3\n') == '4 0\n'
    assert solve('4\n2 3 1 4\n') == '4 0\n'
    assert solve('4\n2 3 4 1\n') == '0 1\n'
    assert solve('4\n2 4 1 3\n') == '2 2\n'
    assert solve('4\n2 4 3 1\n') == '2 1\n'
    assert solve('4\n3 1 2 4\n') == '2 3\n'
    print('OK')

if __name__ == '__main__':
    main()
