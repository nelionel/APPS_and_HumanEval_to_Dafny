import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7 17 120\n') == '119\n'
    assert solve('5 20 100\n') == '100\n'
    assert solve('6 18 100\n') == '100\n'
    print('OK')

if __name__ == '__main__':
    main()
