import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n2\n1\n') == '2\n1\n'
    assert solve('1\n1000000000\n') == '1000000000\n'
    print('OK')

if __name__ == '__main__':
    main()
