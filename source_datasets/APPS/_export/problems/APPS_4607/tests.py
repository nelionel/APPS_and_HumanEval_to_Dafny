import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 5\n') == '5\n'
    assert solve('2 1\n') == '1\n'
    assert solve('11 30\n') == '11\n'
    print('OK')

if __name__ == '__main__':
    main()
