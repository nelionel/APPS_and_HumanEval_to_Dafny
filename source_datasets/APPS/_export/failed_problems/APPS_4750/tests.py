import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n1 2 1 2\n2 6 3 4\n2 4 1 3\n1 2 1 3\n1 4 5 8\n') == '2 1\n4 3\n3 1\n1 3\n4 8\n'
    assert solve('1\n1 2 1 2\n') == '2 1\n'
    assert solve('1\n233 233333 123 456\n') == '456 123\n'
    print('OK')

if __name__ == '__main__':
    main()
