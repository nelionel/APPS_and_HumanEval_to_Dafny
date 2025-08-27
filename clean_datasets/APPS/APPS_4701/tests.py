import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n3\n') == '10\n'
    assert solve('10\n10\n') == '76\n'
    print('OK')

if __name__ == '__main__':
    main()
