import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n') == '11\n'
    assert solve('86\n') == '939587134549734843\n'
    print('OK')

if __name__ == '__main__':
    main()
