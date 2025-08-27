import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('A\n') == 'T\n'
    assert solve('G\n') == 'C\n'
    assert solve('C\n') == 'G\n'
    assert solve('T\n') == 'A\n'
    print('OK')

if __name__ == '__main__':
    main()
