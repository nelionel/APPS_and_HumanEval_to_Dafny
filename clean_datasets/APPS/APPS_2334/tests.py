import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n13 7 6\n6 2\n') == '4\n'
    assert solve('10\n1 10 100 1000 10000 100000 1000000 10000000 100000000 1000000000\n1000000000 999999999\n') == '0\n'
    assert solve('1\n999999999\n499999999 1\n') == '1\n'
    assert solve('1\n1000000000\n333333331 3\n') == '9\n'
    print('OK')

if __name__ == '__main__':
    main()
