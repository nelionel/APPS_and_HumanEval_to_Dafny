import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('20\n1 0 2 3 5 3 2 1 3 2 3 1 4 2 1 4 2 3 2 4\n') == '4 5\n2 2\n'
    assert solve('18\n2 2 3 2 4 3 3 3 0 2 4 2 1 3 2 1 1 1\n') == '3 6\n2 3\n'
    assert solve('6\n2 1 0 2 1 2\n') == '-1\n'
    assert solve('1\n0\n') == '1 1\n1 1\n'
    assert solve('7\n0 1 2 3 4 2 6\n') == '-1\n'
    assert solve('6\n0 0 0 0 0 0\n') == '-1\n'
    assert solve('4\n0 0 0 0\n') == '-1\n'
    print('OK')

if __name__ == '__main__':
    main()
