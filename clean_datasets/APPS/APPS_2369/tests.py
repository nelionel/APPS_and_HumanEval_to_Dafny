import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 2\n1 1 3 4\n') == '11\n'
    assert solve('6 3\n10 10 10 -10 -10 -10\n') == '360\n'
    assert solve('3 1\n1 1 1\n') == '0\n'
    assert solve('10 6\n1000000000 1000000000 1000000000 1000000000 1000000000 0 0 0 0 0\n') == '999998537\n'
    print('OK')

if __name__ == '__main__':
    main()
