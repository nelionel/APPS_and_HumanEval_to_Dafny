import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 5\n3 2 4 1\n') == '4\n'
    assert solve('6 727202214173249351\n6 5 2 5 3 2\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
