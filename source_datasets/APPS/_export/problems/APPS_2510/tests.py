import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 3\n1 2\n3 4\n5 1\n') == '3\n'
    assert solve('4 10\n1 2\n2 1\n1 2\n2 1\n1 2\n1 3\n1 4\n2 3\n2 4\n3 4\n') == '4\n'
    assert solve('10 4\n3 1\n4 1\n5 9\n2 6\n') == '3\n'
    print('OK')

if __name__ == '__main__':
    main()
