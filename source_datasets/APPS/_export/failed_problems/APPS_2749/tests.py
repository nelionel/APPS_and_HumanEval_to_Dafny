import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 2\n3\n2 1 1\n') == '1 1\n2 3\n'
    assert solve('3 5\n5\n1 2 3 4 5\n') == '1 4 4 4 3\n2 5 4 5 3\n2 5 5 5 3\n'
    assert solve('1 1\n1\n1\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
