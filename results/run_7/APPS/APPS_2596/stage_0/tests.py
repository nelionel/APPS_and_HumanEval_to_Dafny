import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 2 10 4\n0 1\n1 1\n0 4\n1 2\n') == '4 1\n5 2\n4 2\n5 3\n'
    assert solve('10 5 20 4\n1 1\n0 4\n1 7\n1 7\n') == '11 6\n7 2\n8 2\n9 2\n'
    print('OK')

if __name__ == '__main__':
    main()
