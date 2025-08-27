import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 2 6\n5 2 1 4 2\n') == '4\n'
    assert solve('5 1 4\n4 2 3 4 1\n') == '1\n'
    assert solve('5 3 3\n1 2 3 1 1\n') == '5\n'
    assert solve('5 4 2\n1 2 1 2 1\n') == '4\n'
    assert solve('1 1 1\n1\n') == '1\n'
    assert solve('5 5 5\n5 5 5 5 5\n') == '5\n'
    print('OK')

if __name__ == '__main__':
    main()
