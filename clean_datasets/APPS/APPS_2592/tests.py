import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7\n1 2 1\n0 0 0\n9 1 7\n2 2 3\n2 3 2\n3 2 2\n4 4 4\n') == '3\n0\n4\n5\n5\n5\n7\n'
    assert solve('2\n2 2 8\n3 2 2\n') == '5\n5\n'
    print('OK')

if __name__ == '__main__':
    main()
