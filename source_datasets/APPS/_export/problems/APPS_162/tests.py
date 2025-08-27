import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 6\n2 3 5\n') == '2\n'
    assert solve('6 7\n1 2 3 4 5 6\n') == '7\n'
    assert solve('5 97\n1 10 50 97 2\n') == '1\n'
    assert solve('5 97\n1 10 50 100 2\n') == '97\n'
    assert solve('100 100\n2 46 24 18 86 90 31 38 84 49 58 28 15 80 14 24 87 56 62 87 41 87 55 71 87 32 41 56 91 32 24 75 43 42 35 30 72 53 31 26 54 61 87 85 36 75 44 31 7 38 77 57 61 54 70 77 45 96 39 57 11 8 91 42 52 15 42 30 92 41 27 26 34 27 3 80 32 86 26 97 63 91 30 75 14 7 19 23 45 11 8 43 44 73 11 56 3 55 63 16\n') == '50\n'
    assert solve('100 91\n13 13 62 96 74 47 81 46 78 21 20 42 4 73 25 30 76 74 58 28 25 52 42 48 74 40 82 9 25 29 17 22 46 64 57 95 81 39 47 86 40 95 97 35 31 98 45 98 47 78 52 63 58 14 89 97 17 95 28 22 20 36 68 38 95 16 2 26 54 47 42 31 31 81 21 21 65 40 82 53 60 71 75 33 96 98 6 22 95 12 5 48 18 27 58 62 5 96 36 75\n') == '7\n'
    assert solve('8 8\n8 7 6 5 4 3 2 1\n') == '1\n'
    assert solve('3 8\n4 3 2\n') == '2\n'
    assert solve('3 8\n2 4 2\n') == '2\n'
    assert solve('3 6\n1 3 2\n') == '2\n'
    assert solve('3 6\n3 2 5\n') == '2\n'
    assert solve('3 8\n4 2 1\n') == '2\n'
    assert solve('5 6\n2 3 5 1 2\n') == '2\n'
    assert solve('2 6\n5 3\n') == '2\n'
    assert solve('4 12\n6 4 3 1\n') == '2\n'
    assert solve('3 18\n1 9 6\n') == '2\n'
    assert solve('3 9\n3 2 1\n') == '3\n'
    assert solve('3 6\n5 3 2\n') == '2\n'
    assert solve('2 10\n5 2\n') == '2\n'
    assert solve('2 18\n6 3\n') == '3\n'
    print('OK')

if __name__ == '__main__':
    main()
