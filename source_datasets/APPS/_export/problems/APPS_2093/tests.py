import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n1 2 3 4 5\n') == '0\n'
    assert solve('3\n8 12 7\n') == '3\n'
    assert solve('3\n3 2 1\n') == '2\n'
    assert solve('5\n2 3 4 5 6\n') == '4\n'
    assert solve('8\n7 2 6 6 5 1 4 9\n') == '9\n'
    assert solve('10\n1000000000 1000000000 1000000000 1000000000 1000000000 1000000000 1000000000 1000000000 1000000000 1000000000\n') == '45\n'
    assert solve('1\n1\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
