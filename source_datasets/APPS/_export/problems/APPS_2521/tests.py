import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n3 1 4 1 5 9\n') == '1\n'
    assert solve('1\n1 2 3\n') == '-1\n'
    assert solve('3\n8 2 2 7 4 6 5 3 8\n') == '5\n'
    print('OK')

if __name__ == '__main__':
    main()
