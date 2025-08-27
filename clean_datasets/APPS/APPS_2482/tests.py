import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 3 1\n1 2\n2 3\n3 4\n2 3\n') == '1 2 2 1\n'
    assert solve('4 2 2\n1 2\n2 3\n1 4\n2 3\n') == '1 2 2 1\n'
    assert solve('7 4 4\n1 2\n2 3\n2 5\n6 7\n3 5\n4 5\n3 4\n6 7\n') == '1 1 2 1 2 2 2\n'
    print('OK')

if __name__ == '__main__':
    main()
