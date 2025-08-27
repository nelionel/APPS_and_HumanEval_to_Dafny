import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n1\n2\n') == '5\n'
    assert solve('5\n2\n1\n2\n1\n1\n') == '14\n'
    assert solve('1\n1\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
