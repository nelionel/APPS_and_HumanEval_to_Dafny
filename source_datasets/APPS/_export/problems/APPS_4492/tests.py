import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 3\n2 2 2\n') == '1\n'
    assert solve('6 1\n1 6 1 2 0 4\n') == '11\n'
    assert solve('5 9\n3 1 4 1 5\n') == '0\n'
    assert solve('2 0\n5 5\n') == '10\n'
    print('OK')

if __name__ == '__main__':
    main()
