import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n2 1\n1\n2 2\n1\n2 1\n2\n2 2\n2\n') == '1\n2\n2\n1\n'
    assert solve('4\n2 1\n1\n2 2\n1\n2 1\n2\n2 2\n2\n') == '1\n2\n2\n1\n'
    assert solve('27\n3 1\n1 1\n3 2\n1 1\n3 3\n1 1\n3 1\n2 1\n3 2\n2 1\n3 3\n2 1\n3 1\n3 1\n3 2\n3 1\n3 3\n3 1\n3 1\n1 2\n3 2\n1 2\n3 3\n1 2\n3 1\n2 2\n3 2\n2 2\n3 3\n2 2\n3 1\n3 2\n3 2\n3 2\n3 3\n3 2\n3 1\n1 3\n3 2\n1 3\n3 3\n1 3\n3 1\n2 3\n3 2\n2 3\n3 3\n2 3\n3 1\n3 3\n3 2\n3 3\n3 3\n3 3\n') == '3\n1\n2\n2\n3\n1\n1\n2\n3\n2\n3\n1\n1\n2\n3\n3\n1\n2\n1\n2\n3\n3\n1\n2\n2\n3\n1\n'
    print('OK')

if __name__ == '__main__':
    main()
