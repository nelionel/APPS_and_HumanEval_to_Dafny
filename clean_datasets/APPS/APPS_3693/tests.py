import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('0 0 6 0 6 6 0 6\n1 3 3 5 5 3 3 1\n') == 'YES\n'
    assert solve('0 0 6 0 6 6 0 6\n7 3 9 5 11 3 9 1\n') == 'NO\n'
    assert solve('6 0 6 6 0 6 0 0\n7 4 4 7 7 10 10 7\n') == 'YES\n'
    assert solve('0 0 6 0 6 6 0 6\n8 4 4 8 8 12 12 8\n') == 'YES\n'
    assert solve('2 2 4 2 4 4 2 4\n0 3 3 6 6 3 3 0\n') == 'YES\n'
    assert solve('-5 -5 5 -5 5 5 -5 5\n-5 7 0 2 5 7 0 12\n') == 'YES\n'
    assert solve('-5 -5 5 -5 5 5 -5 5\n-5 12 0 7 5 12 0 17\n') == 'NO\n'
    assert solve('-5 -5 5 -5 5 5 -5 5\n6 0 0 6 -6 0 0 -6\n') == 'YES\n'
    assert solve('-100 -100 100 -100 100 100 -100 100\n-100 0 0 -100 100 0 0 100\n') == 'YES\n'
    assert solve('92 1 92 98 -5 98 -5 1\n44 60 56 48 44 36 32 48\n') == 'YES\n'
    assert solve('-12 -54 -12 33 -99 33 -99 -54\n-77 -40 -86 -31 -77 -22 -68 -31\n') == 'YES\n'
    assert solve('3 45 19 45 19 61 3 61\n-29 45 -13 29 3 45 -13 61\n') == 'YES\n'
    assert solve('79 -19 79 15 45 15 45 -19\n-1 24 -29 52 -1 80 27 52\n') == 'NO\n'
    assert solve('75 -57 75 -21 39 -21 39 -57\n10 -42 -32 0 10 42 52 0\n') == 'NO\n'
    assert solve('-11 53 9 53 9 73 -11 73\n-10 9 -43 42 -10 75 23 42\n') == 'YES\n'
    assert solve('-10 -36 -10 27 -73 27 -73 -36\n44 -28 71 -55 44 -82 17 -55\n') == 'NO\n'
    assert solve('-63 -15 6 -15 6 54 -63 54\n15 -13 -8 10 15 33 38 10\n') == 'YES\n'
    assert solve('47 15 51 15 51 19 47 19\n19 0 -27 46 19 92 65 46\n') == 'NO\n'
    assert solve('87 -5 87 79 3 79 3 -5\n36 36 78 -6 36 -48 -6 -6\n') == 'YES\n'
    assert solve('-4 56 10 56 10 70 -4 70\n-11 47 -35 71 -11 95 13 71\n') == 'YES\n'
    print('OK')

if __name__ == '__main__':
    main()
