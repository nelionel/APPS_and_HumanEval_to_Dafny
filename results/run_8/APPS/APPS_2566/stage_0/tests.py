import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n2\n0 1 0 0 0 0 0\n100000000\n1 0 0 0 1 0 1\n1\n1 0 0 0 0 0 0\n') == '8\n233333332\n1\n'
    assert solve('1\n13131313\n1 0 1 0 1 1 1\n') == '18383837\n'
    print('OK')

if __name__ == '__main__':
    main()
