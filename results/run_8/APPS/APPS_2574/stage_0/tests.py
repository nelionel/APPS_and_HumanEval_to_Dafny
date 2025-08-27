import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n5\n-1 -2 -3 -4 -5\n6\n-1 -2 -3 1 2 -1\n6\n-1 0 0 0 -1 -1\n6\n-9 -7 -5 -3 -2 1\n') == '-120\n12\n0\n945\n'
    assert solve('1\n5\n-3000 -3000 -3000 3000 3000\n') == '-243000000000000000\n'
    print('OK')

if __name__ == '__main__':
    main()
