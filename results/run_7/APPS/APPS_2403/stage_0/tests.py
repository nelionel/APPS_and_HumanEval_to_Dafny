import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 2 3\n2 3 -1\n') == '10\n1 2 3 \n'
    assert solve('2\n-1 100\n2 -1\n') == '99\n2 1 \n'
    assert solve('10\n-10 -1 2 2 5 -2 -3 -4 2 -6\n-1 -1 2 2 -1 5 5 7 7 9\n') == '-9\n3 4 2 9 5 7 10 8 6 1 \n'
    print('OK')

if __name__ == '__main__':
    main()
