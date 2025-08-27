import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 3\n2 1\n1 2 3\n3 4 5\n') == 'YES\n'
    assert solve('3 3\n3 3\n1 2 3\n3 4 5\n') == 'NO\n'
    assert solve('5 2\n3 1\n1 1 1 1 1\n2 2\n') == 'YES\n'
    assert solve('3 5\n1 1\n5 5 5\n5 5 5 5 5\n') == 'NO\n'
    assert solve('1 1\n1 1\n1\n1\n') == 'NO\n'
    assert solve('3 3\n1 1\n1 2 3\n1 2 3\n') == 'YES\n'
    assert solve('3 3\n1 2\n1 2 3\n1 2 3\n') == 'YES\n'
    assert solve('3 3\n2 2\n1 2 3\n1 2 3\n') == 'NO\n'
    assert solve('10 15\n10 1\n1 1 5 17 22 29 32 36 39 48\n9 10 20 23 26 26 32 32 33 39 43 45 47 49 49\n') == 'YES\n'
    assert solve('10 15\n1 15\n91 91 91 92 92 94 94 95 98 100\n92 92 93 93 93 94 95 96 97 98 98 99 99 100 100\n') == 'YES\n'
    assert solve('15 10\n12 5\n9 25 25 32 32 38 40 41 46 46 48 51 64 64 73\n5 14 30 35 50 52 67 79 89 99\n') == 'YES\n'
    assert solve('15 10\n4 10\n22 32 35 45 45 50 51 55 79 80 83 88 90 92 93\n46 48 52 55 60 60 68 75 80 81\n') == 'YES\n'
    assert solve('20 30\n2 8\n6 7 7 7 7 7 7 8 8 8 8 9 9 9 9 10 10 10 10 10\n1 1 2 2 2 2 2 2 2 3 3 4 5 5 5 5 6 6 6 6 6 6 7 7 7 8 8 9 10 10\n') == 'NO\n'
    assert solve('20 30\n19 29\n1 1 2 2 2 3 4 4 7 7 7 8 8 8 8 8 9 9 9 9\n6 9 9 9 9 9 9 9 9 9 9 9 9 9 9 9 10 10 10 10 10 10 10 10 10 10 10 10 10 10\n') == 'NO\n'
    assert solve('1 1\n1 1\n-1000000000\n30\n') == 'YES\n'
    assert solve('3 3\n1 3\n1 3 3\n3 3 3\n') == 'YES\n'
    assert solve('3 3\n1 1\n3 3 3\n2 2 2\n') == 'NO\n'
    assert solve('5 5\n3 3\n1 5 6 7 8\n1 2 5 6 7\n') == 'NO\n'
    assert solve('3 4\n2 2\n5 6 7\n1 2 3 4\n') == 'NO\n'
    assert solve('3 3\n3 3\n1 2 3\n4 5 6\n') == 'YES\n'
    print('OK')

if __name__ == '__main__':
    main()
