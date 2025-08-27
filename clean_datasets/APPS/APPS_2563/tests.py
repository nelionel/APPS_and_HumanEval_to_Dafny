import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n0709\n1337\n246432\n') == '0079\n1337\n234642\n'
    assert solve('1\n1003\n') == '0013\n'
    print('OK')

if __name__ == '__main__':
    main()
