import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n') == '1 1 2 2\n'
    assert solve('1\n') == '1 1\n'
    assert solve('3\n') == '1 3 1 2 2 3\n'
    assert solve('4\n') == '1 3 3 1 2 4 2 4\n'
    assert solve('10\n') == '1 3 5 7 9 9 7 5 3 1 2 4 6 8 10 8 6 4 2 10\n'
    print('OK')

if __name__ == '__main__':
    main()
