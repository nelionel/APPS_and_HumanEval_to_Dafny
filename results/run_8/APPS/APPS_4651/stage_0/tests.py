import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n5\n5 4 1 3 2\n4\n1 2 4 3\n1\n1\n4\n4 3 2 1\n') == '1 5 2 4 3 \n1 2 3 4 \n1 \n1 4 3 2 \n'
    assert solve('1\n5\n4 2 3 5 1\n') == '1 4 2 3 5 \n'
    print('OK')

if __name__ == '__main__':
    main()
