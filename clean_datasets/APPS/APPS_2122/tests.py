import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 100\n1 2 2 1\n') == '2\n'
    assert solve('4 1\n1 2 2 1\n') == '3\n'
    assert solve('4 2\n1 2 3 1\n') == '3\n'
    assert solve('11 1\n1 2 3 5 1 10 10 1 1 3 5\n') == '9\n'
    assert solve('5 2\n1 2 3 1 2\n') == '4\n'
    assert solve('4 2\n1 2 3 2\n') == '3\n'
    assert solve('1 1\n1\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
