import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n-3 1\n1 3 5 7 9 11\n1000000000 1000000000\n1000000000 1000000000 1000000000 1000000000 1000000000 1000000000\n') == '18\n1000000000000000000\n'
    assert solve('1\n0 0\n1 2 3 4 5 6\n') == '0\n'
    assert solve('1\n-1000000000 -1000000000\n10000 20000 30000 40000 50000 60000\n') == '40000000000000\n'
    print('OK')

if __name__ == '__main__':
    main()
