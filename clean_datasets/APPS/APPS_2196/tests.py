import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n0 1 1 1\n') == '0\n'
    assert solve('1\n3\n') == '3\n'
    assert solve('1\n0\n') == '0\n'
    assert solve('1\n2000000000\n') == '2000000000\n'
    assert solve('1\n1\n') == '1\n'
    assert solve('26\n0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 2 2\n') == '5\n'
    print('OK')

if __name__ == '__main__':
    main()
