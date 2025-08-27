import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n7\n1 7 1 6 4 4 6\n8\n1 1 4 6 4 6 4 7\n3\n3 3 3\n6\n2 5 2 3 1 4\n') == '3\n2\n0\n4\n'
    assert solve('1\n15\n1 2 3 4 5 1 2 3 4 5 1 2 3 4 5\n') == '4\n'
    print('OK')

if __name__ == '__main__':
    main()
