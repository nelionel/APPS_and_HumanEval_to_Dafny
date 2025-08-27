import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 5\n3 7 9\n') == '0 2 1 \n'
    assert solve('4 20\n10 9 19 2\n') == '0 0 1 1 \n'
    assert solve('1 100\n99\n') == '0 \n'
    assert solve('1 1\n2\n') == '2 \n'
    assert solve('16 2\n999999999 999999999 999999999 999999999 999999999 999999999 999999999 999999999 999999999 999999999 999999999 999999999 999999999 999999999 999999999 999999999\n') == '499999999 500000000 499999999 500000000 499999999 500000000 499999999 500000000 499999999 500000000 499999999 500000000 499999999 500000000 499999999 500000000 \n'
    assert solve('1 1\n1\n') == '1 \n'
    assert solve('10 4\n9 5 6 4 3 9 5 1 10 7\n') == '2 1 2 1 0 3 1 0 3 1 \n'
    assert solve('9 9\n1 7 1 8 4 7 9 8 8\n') == '0 0 1 0 1 1 1 1 0 \n'
    print('OK')

if __name__ == '__main__':
    main()
