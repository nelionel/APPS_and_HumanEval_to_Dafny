import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 1\n3 1 4\n5 3 2\n') == '1\n'
    assert solve('7 3\n27 18 28 18 28 46 1000000000\n1000000000 1 7\n1000000000 2 10\n1000000000 3 12\n') == '224489796\n214285714\n559523809\n'
    print('OK')

if __name__ == '__main__':
    main()
