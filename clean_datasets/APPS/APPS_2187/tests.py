import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n4\n5 3 2 5\n5\n1 2 3 5 3\n3\n1 1 1\n') == '3\n2\n0\n'
    assert solve('1\n1\n1\n') == '0\n'
    assert solve('1\n1\n943795198\n') == '0\n'
    assert solve('2\n2\n1 3\n2\n3 1\n') == '0\n2\n'
    assert solve('1\n4\n6 5 5 6\n') == '1\n'
    assert solve('1\n5\n4 4 1 1 1\n') == '3\n'
    print('OK')

if __name__ == '__main__':
    main()
