import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n1 2 3 4\n') == '4 2 1 3\n'
    assert solve('3\n1 2 3\n') == '3 1 2\n'
    assert solve('1\n1000000000\n') == '1000000000\n'
    assert solve('6\n0 6 7 6 7 0\n') == '0 6 6 0 7 7\n'
    print('OK')

if __name__ == '__main__':
    main()
