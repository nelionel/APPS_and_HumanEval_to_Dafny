import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 2\n1 2\n2 3\n1 2 1\n') == '-1'
    assert solve('4 2\n1 2\n3 4\n1 2 3 3\n') == '3\n2\n1\n3\n'
    assert solve('1 0\n1\n') == '1\n1\n'
    assert solve('2 1\n2 1\n2 2\n') == '1\n2\n'
    assert solve('2 1\n2 1\n1 2\n') == '2\n1\n2\n'
    assert solve('4 3\n1 2\n2 3\n3 4\n1 1 3 2\n') == '-1'
    assert solve('4 3\n4 3\n3 2\n2 1\n3 4 4 4\n') == '-1'
    assert solve('4 3\n1 2\n2 3\n3 4\n1 1 1 2\n') == '-1'
    print('OK')

if __name__ == '__main__':
    main()
