import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n1 4 1 1\n') == '2\n'
    assert solve('5\n1 0 1 0 1\n') == '3\n'
    assert solve('1\n1000000000\n') == '1\n'
    assert solve('4\n3 3 3 3\n') == '3\n'
    assert solve('4\n3 3 2 3\n') == '4\n'
    assert solve('16\n1 1 2 3 3 4 5 6 6 6 4 3 2 1 1 1\n') == '6\n'
    assert solve('1\n1\n') == '1\n'
    assert solve('20\n1 2 1 2 1 2 1 2 1 2 1 2 1 2 1 2 1 2 1 2\n') == '11\n'
    assert solve('1\n0\n') == '0\n'
    assert solve('2\n0 1\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
