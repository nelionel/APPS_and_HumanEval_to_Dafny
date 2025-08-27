import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n9\n11\n2\n') == '3\n1 0 2 \n3\n1 2 0 \n1\n0 \n'
    assert solve('1\n2\n') == '1\n0 \n'
    print('OK')

if __name__ == '__main__':
    main()
