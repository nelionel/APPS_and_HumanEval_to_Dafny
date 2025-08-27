import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n3 4 3 2 1\n6 8\n') == '3\n'
    assert solve('5\n0 3 3 4 2\n3 10\n') == '4\n'
    assert solve('2\n2 5\n3 6\n') == '0\n'
    assert solve('3\n0 1 0\n2 10\n') == '0\n'
    assert solve('5\n2 2 2 2 2\n5 5\n') == '0\n'
    assert solve('10\n1 1 1 1 1 1 1 1 1 1\n1 10\n') == '10\n'
    assert solve('10\n1 1 1 1 1 1 1 1 1 1\n5 5\n') == '6\n'
    assert solve('6\n0 0 1 1 0 0\n1 6\n') == '4\n'
    assert solve('7\n3 2 3 3 2 1 1\n5 10\n') == '4\n'
    assert solve('4\n1 0 0 100\n1 100\n') == '4\n'
    assert solve('100\n46 6 71 27 94 59 99 82 5 41 18 89 86 2 31 35 52 18 1 14 54 11 28 83 42 15 13 77 22 70 87 65 79 35 44 71 79 9 95 57 5 59 42 62 66 26 33 66 67 45 39 17 97 28 36 100 52 23 68 29 83 6 61 85 71 2 85 98 85 65 95 53 35 96 29 28 82 80 52 60 61 46 46 80 11 3 35 6 12 10 64 7 7 7 65 93 58 85 20 12\n2422 2429\n') == '52\n'
    assert solve('10\n3 6 1 5 3 7 0 1 0 8\n16 18\n') == '6\n'
    assert solve('10\n3 3 0 4 0 5 2 10 7 0\n10 24\n') == '8\n'
    assert solve('10\n9 4 7 7 1 3 7 3 8 5\n23 31\n') == '7\n'
    assert solve('10\n9 6 9 5 5 4 3 3 9 10\n9 54\n') == '10\n'
    assert solve('10\n2 4 8 5 2 2 2 5 6 2\n14 24\n') == '7\n'
    assert solve('10\n10 58 86 17 61 12 75 93 37 30\n10 469\n') == '10\n'
    assert solve('10\n56 36 0 28 68 54 34 48 28 92\n92 352\n') == '10\n'
    assert solve('10\n2 81 94 40 74 62 39 70 87 86\n217 418\n') == '8\n'
    assert solve('10\n48 93 9 96 70 14 100 93 44 79\n150 496\n') == '8\n'
    print('OK')

if __name__ == '__main__':
    main()
