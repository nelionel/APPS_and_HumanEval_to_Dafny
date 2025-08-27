import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('A B\n') == '<\n'
    assert solve('E C\n') == '>\n'
    assert solve('F F\n') == '=\n'
    print('OK')

if __name__ == '__main__':
    main()
