import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7\n1 1 1 1\n2 2 2 2\n1 2 3 4\n4 3 2 1\n228 21 11 3\n239 21 11 3\n1000000 1 1000000 1\n') == '1\n2\n1\n5\n534\n-1\n500000500000\n'
    assert solve('1\n1000000 1000000 1 1000000\n') == '1000000\n'
    print('OK')

if __name__ == '__main__':
    main()
