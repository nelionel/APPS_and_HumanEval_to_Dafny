import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n7\n0 0 1 0 1 0 1\n3\n1 0 0\n5\n1 1 0 0 1\n6\n1 0 0 0 0 1\n5\n1 1 0 1 1\n') == '2\n0\n2\n4\n1\n'
    assert solve('1\n8\n0 0 0 1 1 1 1 1\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
