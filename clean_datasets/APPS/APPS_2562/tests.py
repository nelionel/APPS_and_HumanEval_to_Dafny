import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n3 3 1\n') == '12\n'
    assert solve('4\n2 3 4 6\n') == '39\n'
    print('OK')

if __name__ == '__main__':
    main()
