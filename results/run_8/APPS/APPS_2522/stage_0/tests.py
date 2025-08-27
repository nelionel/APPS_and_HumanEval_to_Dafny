import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\n1 1 1 2 2 3\n1 1 1 2 2 3\n') == 'Yes\n2 2 3 1 1 1\n'
    assert solve('3\n1 1 2\n1 1 3\n') == 'No\n'
    assert solve('4\n1 1 2 3\n1 2 3 3\n') == 'Yes\n3 3 1 2\n'
    print('OK')

if __name__ == '__main__':
    main()
