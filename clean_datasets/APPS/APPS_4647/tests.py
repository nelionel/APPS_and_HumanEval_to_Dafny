import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('9\n0 1 1 1 0 0 0 0 1\n1 2\n1 3\n3 4\n3 5\n2 6\n4 7\n6 8\n5 9\n') == '2 2 2 2 2 1 1 0 2 \n'
    assert solve('4\n0 0 1 0\n1 2\n1 3\n1 4\n') == '0 -1 1 -1 \n'
    print('OK')

if __name__ == '__main__':
    main()
