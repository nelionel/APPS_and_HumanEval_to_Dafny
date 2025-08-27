import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n5\n0 1 2 3 4\n4\n-3 1 1 1\n') == '1\n1 \n4\n1 4 3 2 \n'
    assert solve('1\n10\n-9 1 -1 -6 0 -4 4 4 8 2\n') == '3\n10 8 4 \n'
    assert solve('1\n10\n-9 1 -7 -6 2 2 1 1 5 1\n') == '3\n10 9 4 \n'
    assert solve('1\n10\n-3 -3 -3 -3 -3 -3 -3 -2 7 7\n') == '7\n10 3 6 9 2 5 8 \n'
    print('OK')

if __name__ == '__main__':
    main()
