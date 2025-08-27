import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('10 3\n4 5 6\n') == 'Yes\n'
    assert solve('20 3\n4 5 6\n') == 'No\n'
    assert solve('210 5\n31 41 59 26 53\n') == 'Yes\n'
    assert solve('211 5\n31 41 59 26 53\n') == 'No\n'
    print('OK')

if __name__ == '__main__':
    main()
