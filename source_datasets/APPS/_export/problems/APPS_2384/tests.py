import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\n1 2 3 4 5 6\n') == '12\n'
    assert solve('5\n-1000 -100 -10 0 10\n') == '0\n'
    assert solve('10\n1000000000 1000000000 1000000000 1000000000 1000000000 1000000000 1000000000 1000000000 1000000000 1000000000\n') == '5000000000\n'
    assert solve('27\n18 -28 18 28 -45 90 -45 23 -53 60 28 -74 -71 35 -26 -62 49 -77 57 24 -70 -93 69 -99 59 57 -49\n') == '295\n'
    print('OK')

if __name__ == '__main__':
    main()
