import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 1\n2 3 1 2\n3') == '17\n'
    assert solve('5 2\n3 5 2 2 4\n1 4') == '71\n'
    print('OK')

if __name__ == '__main__':
    main()
