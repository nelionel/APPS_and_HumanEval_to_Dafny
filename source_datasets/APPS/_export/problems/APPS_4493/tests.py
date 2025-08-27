import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 0 1\n2 1 2\n1 0 1\n') == 'Yes\n'
    assert solve('2 2 2\n2 1 2\n2 2 2\n') == 'No\n'
    assert solve('0 8 8\n0 8 8\n0 8 8\n') == 'Yes\n'
    assert solve('1 8 6\n2 9 7\n0 7 7\n') == 'No\n'
    print('OK')

if __name__ == '__main__':
    main()
