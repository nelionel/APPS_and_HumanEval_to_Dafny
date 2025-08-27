import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n0 1\n1 0\n0 1\n1 1\n0 1\n') == '3\n'
    assert solve('2\n0 0\n0 0\n') == '0\n'
    assert solve('3\n0 1\n1 1\n1 1\n') == '1\n'
    assert solve('8\n0 1\n1 0\n0 1\n1 1\n0 1\n1 0\n0 1\n1 0\n') == '7\n'
    assert solve('8\n1 0\n1 0\n1 0\n0 1\n0 1\n1 1\n1 1\n0 1\n') == '6\n'
    assert solve('15\n0 0\n0 0\n0 0\n0 0\n0 0\n0 0\n0 0\n0 0\n0 0\n0 0\n0 0\n0 0\n0 0\n0 0\n0 0\n') == '0\n'
    assert solve('5\n1 0\n1 0\n1 0\n0 1\n0 1\n') == '4\n'
    print('OK')

if __name__ == '__main__':
    main()
