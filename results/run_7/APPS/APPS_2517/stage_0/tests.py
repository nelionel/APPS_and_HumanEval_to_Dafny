import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 3 3\n1 2 3\n1 2 1\n2 3 1\n3 1 4\n') == '2\n'
    assert solve('3 3 2\n1 3\n2 3 2\n1 3 6\n1 2 2\n') == '4\n'
    assert solve('4 6 3\n2 3 4\n1 2 4\n2 3 3\n4 3 1\n1 4 1\n4 2 2\n3 1 6\n') == '3\n'
    print('OK')

if __name__ == '__main__':
    main()
