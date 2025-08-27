import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 2 3\n') == '0\n'
    assert solve('4\n1 5 2 5\n') == '2\n'
    assert solve('1\n1\n') == '0\n'
    assert solve('1\n548\n') == '0\n'
    assert solve('2\n1 1\n') == '0\n'
    assert solve('3\n3 2 3\n') == '1\n'
    assert solve('2\n1 1000\n') == '0\n'
    assert solve('3\n1 2 1\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
