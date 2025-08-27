import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 5\n4 2 1\n2 3 1\n') == '2\n'
    assert solve('3 8\n4 2 1\n2 3 1\n') == '0\n'
    assert solve('11 14\n3 1 4 1 5 9 2 6 5 3 5\n8 9 7 9 3 2 3 8 4 6 2\n') == '12\n'
    print('OK')

if __name__ == '__main__':
    main()
