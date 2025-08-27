import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('8\n3 6 5 4 2 7 1 8\n') == 'BAAAABAB\n'
    assert solve('15\n3 11 2 5 10 9 7 13 15 8 4 12 6 1 14\n') == 'ABAAAABBBAABAAB\n'
    assert solve('1\n1\n') == 'B\n'
    assert solve('2\n1 2\n') == 'AB\n'
    assert solve('2\n2 1\n') == 'BA\n'
    assert solve('10\n1 2 3 4 5 6 7 8 9 10\n') == 'AAAAABBBBB\n'
    assert solve('40\n5 40 6 27 39 37 17 34 3 30 28 13 12 8 11 10 31 4 1 16 38 22 29 35 33 23 7 9 24 14 18 26 19 21 15 36 2 20 32 25\n') == 'ABABBBABABAAAAAABAAABBBBBBAAAABABBABABBB\n'
    assert solve('3\n1 2 3\n') == 'ABB\n'
    assert solve('3\n1 3 2\n') == 'ABB\n'
    assert solve('3\n2 1 3\n') == 'AAB\n'
    assert solve('3\n2 3 1\n') == 'BBA\n'
    assert solve('3\n3 1 2\n') == 'BAA\n'
    assert solve('3\n3 2 1\n') == 'BBA\n'
    assert solve('4\n3 4 1 2\n') == 'BBAA\n'
    assert solve('5\n1 4 2 3 5\n') == 'ABABB\n'
    assert solve('6\n5 3 6 1 4 2\n') == 'BBBAAA\n'
    assert solve('7\n1 2 3 6 7 4 5\n') == 'AAABBBB\n'
    assert solve('8\n6 2 1 8 5 7 3 4\n') == 'BAABBBAA\n'
    assert solve('9\n1 6 4 5 9 8 7 3 2\n') == 'ABABBBBAA\n'
    assert solve('10\n5 1 6 2 8 3 4 10 9 7\n') == 'BAAABABBBB\n'
    print('OK')

if __name__ == '__main__':
    main()
