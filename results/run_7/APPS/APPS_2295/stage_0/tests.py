import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n1 2\n') == '1.500000\n'
    assert solve('2\n2 2\n') == '1.000000\n'
    assert solve('10\n9 6 8 5 5 2 8 9 2 2\n') == '3.100000\n'
    assert solve('20\n49 33 9 8 50 21 12 44 23 39 24 10 17 4 17 40 24 19 27 21\n') == '7.010000\n'
    assert solve('1\n1000000\n') == '1.000000\n'
    print('OK')

if __name__ == '__main__':
    main()
