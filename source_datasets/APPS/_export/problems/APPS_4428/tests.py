import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n1 3 1 1 4\n') == '5\n'
    assert solve('5\n1 3 2 1 4\n') == '4\n'
    assert solve('3\n4 1 2\n') == '0\n'
    assert solve('1\n1000000000\n') == '0\n'
    assert solve('2\n1 1\n') == '1\n'
    assert solve('5\n1 3 5 4 5\n') == '9\n'
    print('OK')

if __name__ == '__main__':
    main()
