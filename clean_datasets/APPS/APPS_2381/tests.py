import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 2\n1 2 -3 -4\n') == '12\n'
    assert solve('4 3\n-1 -2 -3 -4\n') == '1000000001\n'
    assert solve('2 1\n-1 1000000000\n') == '1000000000\n'
    assert solve('10 10\n1000000000 100000000 10000000 1000000 100000 10000 1000 100 10 1\n') == '999983200\n'
    print('OK')

if __name__ == '__main__':
    main()
