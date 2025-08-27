import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n3 1\n1 1\n-1 0\n2 1\n3 0\n') == '1 2 4 \n'
    assert solve('5\n-1 0\n1 1\n1 1\n2 0\n3 0\n') == '-1\n'
    assert solve('8\n2 1\n-1 0\n1 0\n1 1\n1 1\n4 0\n5 1\n7 0\n') == '5 \n'
    assert solve('1\n-1 0\n') == '-1\n'
    print('OK')

if __name__ == '__main__':
    main()
