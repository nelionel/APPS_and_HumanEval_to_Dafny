import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n2 1 5 4 3\n') == '4\nLRRR\n'
    assert solve('7\n1 3 5 6 7 4 2\n') == '7\nLRLRLLL\n'
    assert solve('3\n1 2 3\n') == '3\nLLL\n'
    assert solve('4\n1 2 4 3\n') == '4\nLLRL\n'
    assert solve('10\n1 2 5 9 10 8 7 6 4 3\n') == '10\nLLRRLRRRLL\n'
    assert solve('100\n2 3 4 6 7 8 9 12 13 14 15 16 17 19 20 21 24 25 27 28 31 32 34 40 42 43 45 46 47 49 54 55 58 59 60 61 62 63 68 71 74 75 80 81 82 85 86 87 88 89 91 92 95 96 98 99 100 97 94 93 90 84 83 79 78 77 76 73 72 70 69 67 66 65 64 57 56 53 52 51 50 48 44 41 39 38 37 36 35 33 30 29 26 23 22 18 11 10 5 1\n') == '100\nRLLLRLLLLRRLLLLLLRLLLRRLLRLLRRLLRLRRRRRLRLLRLLLRLRRRRLLRRLLLLLLRRRRLRRLRRLLRRRRLLLRRLLLLLRLLRRLLRLLL\n'
    assert solve('20\n1 5 7 8 9 11 13 15 17 20 19 18 16 14 12 4 3 10 6 2\n') == '13\nLRLRLLLRLLLLL\n'
    assert solve('51\n1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51\n') == '51\nLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLLL\n'
    assert solve('1\n1\n') == '1\nL\n'
    assert solve('2\n1 2\n') == '2\nLL\n'
    assert solve('20\n19 20 2 11 16 3 1 12 9 8 18 17 7 15 4 10 6 5 13 14\n') == '3\nRLL\n'
    assert solve('19\n10 1 11 12 8 5 2 13 6 3 9 17 14 7 18 4 15 19 16\n') == '3\nLRR\n'
    assert solve('2\n2 1\n') == '2\nRL\n'
    assert solve('19\n14 1 19 3 4 11 10 5 18 16 12 2 13 6 15 8 7 17 9\n') == '3\nRLR\n'
    assert solve('9\n3 7 2 5 6 9 4 8 1\n') == '4\nRLLR\n'
    assert solve('5\n5 1 4 3 2\n') == '4\nRRRL\n'
    assert solve('17\n10 17 13 12 11 15 6 8 5 3 16 9 2 7 1 4 14\n') == '3\nLRL\n'
    assert solve('16\n7 15 3 11 4 14 8 9 16 1 2 10 5 6 12 13\n') == '3\nLRL\n'
    assert solve('7\n3 2 5 6 7 1 4\n') == '2\nLR\n'
    assert solve('5\n5 3 4 1 2\n') == '2\nRL\n'
    print('OK')

if __name__ == '__main__':
    main()
