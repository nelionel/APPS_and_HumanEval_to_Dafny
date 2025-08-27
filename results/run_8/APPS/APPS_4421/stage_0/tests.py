import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7 2\n1 2 2 3 2 4 10\n') == '6\n'
    assert solve('8 2\n1 2 2 3 2 4 6 10\n') == '8\n'
    assert solve('7 3\n1 2 2 3 2 4 5\n') == '4\n'
    assert solve('1 2\n120\n') == '0\n'
    assert solve('2 9\n80 1\n') == '2\n'
    assert solve('2 9\n81 1\n') == '0\n'
    assert solve('3 1\n1 1 1\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
