import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('H H\n') == 'H\n'
    assert solve('D H\n') == 'D\n'
    assert solve('D D\n') == 'H\n'
    print('OK')

if __name__ == '__main__':
    main()
