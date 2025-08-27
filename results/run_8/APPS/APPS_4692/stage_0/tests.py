import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('21\n') == '27\n'
    assert solve('12\n') == '36\n'
    print('OK')

if __name__ == '__main__':
    main()
