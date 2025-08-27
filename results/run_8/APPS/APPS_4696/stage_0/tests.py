import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 4\n') == 'Even\n'
    assert solve('1 21\n') == 'Odd\n'
    print('OK')

if __name__ == '__main__':
    main()
