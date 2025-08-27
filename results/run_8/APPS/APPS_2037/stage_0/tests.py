import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 11\n2 3 1 2 2 2 3 2 2 3 1\n') == '00100000001\n'
    assert solve('4 8\n4 1 3 3 2 3 3 3\n') == '00001000\n'
    assert solve('5 20\n1 4 4 2 1 1 3 5 4 2 2 4 5 2 3 3 4 5 1 4\n') == '00000001000000100100\n'
    assert solve('1 1\n1\n') == '1\n'
    assert solve('1 20\n1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1\n') == '11111111111111111111\n'
    assert solve('10 1\n1\n') == '0\n'
    assert solve('10000 10\n10000 9999 9998 9997 9996 9995 9994 9993 9992 9991\n') == '0000000000\n'
    assert solve('5 2\n3 3\n') == '00\n'
    print('OK')

if __name__ == '__main__':
    main()
