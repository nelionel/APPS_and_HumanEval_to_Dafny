import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n0 0 1\n0 0 1\n1 1 0\n') == '1\n'
    assert solve('4\n0 1 1 1\n1 0 1 1\n1 1 0 1\n1 1 1 0\n') == '12\n'
    assert solve('3\n0 0 0\n0 0 1\n0 1 0\n') == '0\n'
    assert solve('4\n0 0 0 1\n0 0 0 0\n0 0 0 1\n1 0 1 0\n') == '0\n'
    assert solve('4\n0 0 1 0\n0 0 0 1\n1 0 0 0\n0 1 0 0\n') == '0\n'
    assert solve('10\n0 0 0 0 0 0 1 0 0 0\n0 0 0 0 0 0 0 0 0 0\n0 0 0 1 0 0 0 0 0 0\n0 0 1 0 0 0 0 0 0 0\n0 0 0 0 0 0 0 0 0 0\n0 0 0 0 0 0 0 0 0 0\n1 0 0 0 0 0 0 0 0 0\n0 0 0 0 0 0 0 0 0 0\n0 0 0 0 0 0 0 0 0 0\n0 0 0 0 0 0 0 0 0 0\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
