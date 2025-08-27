import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n2\n1 100\n4\n1 2 3 6\n') == '-100 1 \n-2 1 -6 3 \n'
    assert solve('6\n6\n-1 1 1 1 1 1\n6\n1 -1 1 1 1 1\n6\n1 1 -1 1 1 1\n6\n1 1 1 -1 1 1\n6\n1 1 1 1 -1 1\n6\n1 1 1 1 1 -1\n') == '-1 -1 -1 1 -1 1 \n1 1 -1 1 -1 1 \n-1 1 -1 -1 -1 1 \n-1 1 1 1 -1 1 \n-1 1 -1 1 -1 -1 \n-1 1 -1 1 1 1 \n'
    print('OK')

if __name__ == '__main__':
    main()
