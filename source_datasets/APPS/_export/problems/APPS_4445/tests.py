import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n1 5 7 8 2\n') == '0\n'
    assert solve('6\n5 1 2 4 6 3\n') == '0\n'
    assert solve('2\n1000000 1000000\n') == '1000000\n'
    assert solve('5\n2 1 1 1 1\n') == '2\n'
    assert solve('5\n1 1 1 1 1\n') == '4\n'
    print('OK')

if __name__ == '__main__':
    main()
