import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n3 2\n1 3 5\n4 1\n5 2 3 5\n') == '2\n2\n'
    assert solve('1\n3 1383\n1 2 3\n') == '1\n'
    assert solve('1\n3 3\n1 2 3\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
