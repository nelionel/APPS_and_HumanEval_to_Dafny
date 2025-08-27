import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 1\n') == '1 1 2 \n'
    assert solve('5\n1 1 3 3\n') == '1 1 1 2 3 \n'
    assert solve('10\n1 1 2 4 2 4 1 8 8\n') == '1 1 1 1 1 1 2 2 3 6 \n'
    assert solve('10\n1 2 2 3 3 4 4 5 5\n') == '1 1 1 1 1 2 2 3 5 5 \n'
    assert solve('10\n1 1 1 1 1 1 1 1 1\n') == '1 1 1 1 1 1 1 1 1 9 \n'
    assert solve('2\n1\n') == '1 1 \n'
    assert solve('1\n\n') == '1 \n'
    print('OK')

if __name__ == '__main__':
    main()
