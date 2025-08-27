import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n5 2 3 4 1\n') == 'YES\n'
    assert solve('5\n2 4 3 5 1\n') == 'NO\n'
    assert solve('7\n1 2 3 4 5 6 7\n') == 'YES\n'
    assert solve('2\n1 2\n') == 'YES\n'
    assert solve('11\n7 11 8 5 1 9 10 6 3 4 2\n') == 'NO\n'
    assert solve('6\n1 2 6 4 5 3\n') == 'YES\n'
    assert solve('44\n1 2 3 4 5 6 7 8 9 10 22 12 13 14 15 16 17 18 19 20 21 11 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44\n') == 'YES\n'
    assert solve('9\n1 9 7 5 3 4 8 2 6\n') == 'NO\n'
    assert solve('50\n43 20 27 29 33 34 2 15 50 18 23 3 13 19 12 1 11 7 32 48 35 36 41 44 22 24 6 30 45 46 5 25 37 16 26 4 47 39 28 8 42 9 31 21 10 49 40 17 14 38\n') == 'NO\n'
    assert solve('32\n32 31 30 29 28 27 26 25 24 23 22 21 20 19 18 17 16 15 14 13 12 11 10 9 8 7 6 5 4 3 2 1\n') == 'NO\n'
    assert solve('29\n1 2 3 4 5 6 7 8 9 10 11 18 13 14 15 16 17 12 19 20 21 22 23 24 25 26 27 28 29\n') == 'YES\n'
    assert solve('27\n1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 25 22 23 24 21 26 27\n') == 'YES\n'
    assert solve('31\n1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 20 19 18 21 22 23 24 25 26 27 28 29 30 31\n') == 'YES\n'
    assert solve('21\n1 2 3 4 5 10 7 8 9 6 11 12 13 14 15 16 17 18 19 20 21\n') == 'YES\n'
    assert solve('33\n1 2 12 4 5 6 7 8 9 10 11 3 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33\n') == 'YES\n'
    assert solve('5\n2 3 1 4 5\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
