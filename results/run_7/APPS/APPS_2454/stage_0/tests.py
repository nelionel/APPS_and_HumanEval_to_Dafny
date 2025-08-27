import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n1 2\n') == '4\n'
    assert solve('3\n1 2\n2 3\n') == '10\n'
    assert solve('4\n1 2\n2 3\n3 4\n') == '24\n'
    print('OK')

if __name__ == '__main__':
    main()
