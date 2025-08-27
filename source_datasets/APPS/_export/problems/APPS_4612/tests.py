import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 3\n') == '2\n'
    assert solve('7 4\n') == '6\n'
    assert solve('5 5\n') == '5\n'
    print('OK')

if __name__ == '__main__':
    main()
