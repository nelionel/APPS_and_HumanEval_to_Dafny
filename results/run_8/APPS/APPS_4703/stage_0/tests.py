import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('125\n') == '176\n'
    assert solve('9999999999\n') == '12656242944\n'
    print('OK')

if __name__ == '__main__':
    main()
