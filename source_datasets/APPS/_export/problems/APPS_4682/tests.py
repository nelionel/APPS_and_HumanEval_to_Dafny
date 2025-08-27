import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n4\n2\n') == '7\n'
    assert solve('4\n4\n4\n') == '16\n'
    print('OK')

if __name__ == '__main__':
    main()
