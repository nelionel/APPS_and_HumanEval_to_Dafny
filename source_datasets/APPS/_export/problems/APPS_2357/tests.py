import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n1\n1\n6\n1 2 3 4 5 1\n9\n4 1 2 4 5 4 3 2 1\n4\n3 3 3 3\n') == '-1\n6\n3\n2\n'
    assert solve('1\n2\n2 2\n') == '2\n'
    assert solve('1\n11\n1 1 1 1 1 1 1 1 1 1 1\n') == '2\n'
    assert solve('1\n12\n1 1 1 1 1 1 1 1 1 1 1 1\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
