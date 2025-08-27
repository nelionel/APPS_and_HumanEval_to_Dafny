import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6 9 2\n1 3 3 7 4 2\n') == '54\n'
    assert solve('3 1000000000 1\n1000000000 987654321 1000000000\n') == '1000000000000000000\n'
    assert solve('69 10 2\n2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59 60 61 62 63 64 65 66 67 68 69 70\n') == '697\n'
    assert solve('2 7 2\n6 7\n') == '47\n'
    assert solve('2 2 1\n2 1\n') == '3\n'
    assert solve('6 9 2\n1 5 5 5 5 5\n') == '45\n'
    print('OK')

if __name__ == '__main__':
    main()
