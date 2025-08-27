import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n3 5 2 1 4\n4 3 2 5 1\n') == '2\n'
    assert solve('7\n5 2 3 6 7 1 4\n2 3 6 7 1 4 5\n') == '6\n'
    assert solve('2\n1 2\n1 2\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
