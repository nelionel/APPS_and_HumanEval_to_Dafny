import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 1\n') == '2\n'
    assert solve('2 1\n') == '3\n'
    assert solve('2 3\n') == '1\n'
    assert solve('1 2\n') == '3\n'
    assert solve('1 3\n') == '2\n'
    assert solve('3 2\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
