import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 3\n1 3 1\n') == '9\n'
    assert solve('5 5\n1 1 4 2 2\n') == '1000\n'
    assert solve('6 2\n1 1 2 2 1 1\n') == '16\n'
    assert solve('15 10\n1 5 5 6 2 4 9 7 2 4 8 7 8 8 9\n') == '809573316\n'
    assert solve('100 100\n82 51 81 14 37 17 78 92 64 15 8 86 89 8 87 77 66 10 15 12 100 25 92 47 21 78 20 63 13 49 41 36 41 79 16 87 87 69 3 76 80 60 100 49 70 59 72 8 38 71 45 97 71 14 76 54 81 4 59 46 39 29 92 3 49 22 53 99 59 52 74 31 92 43 42 23 44 9 82 47 7 40 12 9 3 55 37 85 46 22 84 52 98 41 21 77 63 17 62 91\n') == '490987641\n'
    assert solve('10 100000\n48997 48997 22146 22146 22146 22146 22146 22146 22146 48997\n') == '921332324\n'
    assert solve('1 1\n1\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
