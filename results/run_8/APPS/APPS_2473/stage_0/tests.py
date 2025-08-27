import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 4\n1 4\n3 3\n6 2\n8 1\n') == '21\n'
    assert solve('4 2\n0 0\n1 1\n2 2\n3 3\n') == '1\n'
    assert solve('4 3\n-1000000000 -1000000000\n1000000000 1000000000\n-999999999 999999999\n999999999 -999999999\n') == '3999999996000000001\n'
    print('OK')

if __name__ == '__main__':
    main()
