import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\n') == '3\n'
    assert solve('2\n') == '2\n'
    assert solve('11\n') == '5\n'
    print('OK')

if __name__ == '__main__':
    main()
