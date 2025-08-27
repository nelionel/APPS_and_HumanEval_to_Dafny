import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n2 1 1\n') == '2\n'
    assert solve('4\n1 1 1 1\n') == '7\n'
    assert solve('1\n0\n') == '0\n'
    assert solve('1\n1\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
