import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 4\n269-6650\n') == 'Yes\n'
    assert solve('1 1\n---\n') == 'No\n'
    assert solve('1 2\n7444\n') == 'No\n'
    print('OK')

if __name__ == '__main__':
    main()
