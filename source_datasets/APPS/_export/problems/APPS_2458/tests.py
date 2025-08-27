import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 2\n1 3\n2 3\n4 4\n') == '6\n5\n5\n'
    assert solve('1 1\n1 3\n') == '14\n'
    assert solve('1 2\n64329 79425\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
