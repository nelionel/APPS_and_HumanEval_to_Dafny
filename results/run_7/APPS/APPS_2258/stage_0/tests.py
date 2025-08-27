import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n3 1 2\n') == '2\n1 3\n1 2\n'
    assert solve('4\n1 8 1 6\n') == '2\n2 4\n2 3\n'
    assert solve('5\n1 1 1 2 2\n') == '0\n'
    assert solve('5\n3 4 3 1 2\n') == '7\n1 5\n3 5\n2 5\n1 4\n3 4\n2 4\n2 3\n'
    assert solve('1\n1\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
