import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n2 1 2\n') == '3\n1\n0\n'
    assert solve('5\n1 2 3 4 5\n') == '5\n2\n1\n1\n1\n'
    assert solve('4\n1 3 3 3\n') == '4\n1\n0\n0\n'
    print('OK')

if __name__ == '__main__':
    main()
