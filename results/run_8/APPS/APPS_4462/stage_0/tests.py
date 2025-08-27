import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 10 100\n') == 'Yes\n'
    assert solve('4\n1 2 3 4\n') == 'No\n'
    assert solve('3\n1 4 1\n') == 'Yes\n'
    assert solve('2\n1 1\n') == 'No\n'
    assert solve('6\n2 7 1 8 2 8\n') == 'Yes\n'
    print('OK')

if __name__ == '__main__':
    main()
