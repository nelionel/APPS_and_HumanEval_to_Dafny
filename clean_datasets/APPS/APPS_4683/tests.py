import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 2 3\n') == '11\n'
    assert solve('4\n141421356 17320508 22360679 244949\n') == '437235829\n'
    print('OK')

if __name__ == '__main__':
    main()
