import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 3 6\n') == 'safe\n'
    assert solve('6 5 1\n') == 'delicious\n'
    assert solve('3 7 12\n') == 'dangerous\n'
    print('OK')

if __name__ == '__main__':
    main()
