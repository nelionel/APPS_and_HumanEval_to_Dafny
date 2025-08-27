import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7\n1 2 1 1 2 2 1\n') == '8\n'
    assert solve('3\n1 1 1\n') == '1\n'
    assert solve('5\n1 2 3 4 5\n') == '0\n'
    assert solve('24\n1 2 3 4 1 2 3 4 1 2 3 4 1 2 3 4 1 2 3 4 1 2 3 4\n') == '114\n'
    assert solve('1\n1\n') == '0\n'
    assert solve('2\n1 2\n') == '0\n'
    assert solve('2\n1 1\n') == '0\n'
    assert solve('4\n1 1 2 2\n') == '1\n'
    assert solve('5\n1 1 2 2 2\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
