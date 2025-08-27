import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 1\n2 2\n3 1\n') == '3\n'
    assert solve('4\n2 3\n2 2\n2 1\n2 4\n') == '0\n'
    assert solve('3\n1 1\n1 1\n2 3\n') == '4\n'
    assert solve('3\n3 3\n3 3\n3 3\n') == '0\n'
    assert solve('1\n1 1\n') == '0\n'
    assert solve('2\n1 2\n2 1\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
