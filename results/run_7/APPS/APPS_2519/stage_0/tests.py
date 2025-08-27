import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 3\n1 2 2 4 5\n') == '7.000000000000\n'
    assert solve('4 1\n6 6 6 6\n') == '3.500000000000\n'
    assert solve('10 4\n17 13 13 12 15 20 10 13 17 11\n') == '32.000000000000\n'
    print('OK')

if __name__ == '__main__':
    main()
