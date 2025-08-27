import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 3 2 2\n') == '2 2\n1 2\n1 1\n1 3\n2 3\n2 1\n3 1\n3 2\n3 3\n'
    assert solve('3 4 2 2\n') == '2 2\n1 2\n1 1\n1 3\n1 4\n2 4\n2 3\n2 1\n3 1\n3 2\n3 3\n3 4\n'
    assert solve('4 4 2 3\n') == '2 3\n1 3\n1 1\n1 2\n1 4\n2 4\n2 2\n2 1\n3 1\n3 2\n3 3\n3 4\n4 4\n4 3\n4 2\n4 1\n'
    assert solve('4 3 3 2\n') == '3 2\n1 2\n1 1\n1 3\n2 3\n2 2\n2 1\n3 1\n3 3\n4 3\n4 2\n4 1\n'
    assert solve('4 3 2 2\n') == '2 2\n1 2\n1 1\n1 3\n2 3\n2 1\n3 1\n3 2\n3 3\n4 3\n4 2\n4 1\n'
    assert solve('4 4 3 2\n') == '3 2\n1 2\n1 1\n1 3\n1 4\n2 4\n2 3\n2 2\n2 1\n3 1\n3 3\n3 4\n4 4\n4 3\n4 2\n4 1\n'
    assert solve('4 4 2 2\n') == '2 2\n1 2\n1 1\n1 3\n1 4\n2 4\n2 3\n2 1\n3 1\n3 2\n3 3\n3 4\n4 4\n4 3\n4 2\n4 1\n'
    assert solve('4 4 3 3\n') == '3 3\n1 3\n1 1\n1 2\n1 4\n2 4\n2 3\n2 2\n2 1\n3 1\n3 2\n3 4\n4 4\n4 3\n4 2\n4 1\n'
    print('OK')

if __name__ == '__main__':
    main()
