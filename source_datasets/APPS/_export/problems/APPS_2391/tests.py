import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n0 2 1\n1 2 3\n') == '1 3\n'
    assert solve('5\n0 0 0 0 0\n2 2 2 2 2\n') == '0 2\n1 2\n2 2\n3 2\n4 2\n'
    assert solve('6\n0 1 3 7 6 4\n1 5 4 6 2 3\n') == '2 2\n5 5\n'
    assert solve('2\n1 2\n0 0\n') == ''
    print('OK')

if __name__ == '__main__':
    main()
