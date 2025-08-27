import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 6\n1 5\n') == '8\n2 3 -1 0 6 4 \n'
    assert solve('3 5\n0 3 1\n') == '7\n5 2 4 -1 -2 \n'
    print('OK')

if __name__ == '__main__':
    main()
