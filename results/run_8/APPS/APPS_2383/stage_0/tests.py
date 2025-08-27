import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n2 1 2\n') == '1\n'
    assert solve('3\n2 2 2\n') == '-1\n'
    assert solve('10\n3 1 4 1 5 9 2 6 5 3\n') == '7\n'
    assert solve('1\n1\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
