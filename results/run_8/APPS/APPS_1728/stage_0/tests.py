import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\n1 2 2 1 5\n2 1 1 1 1 1\n') == '3\n'
    assert solve('7\n1 1 2 3 1 4\n3 3 1 1 1 2 3\n') == '5\n'
    assert solve('2\n1\n2 2\n') == '1\n'
    assert solve('3\n1 1\n2 2 2\n') == '1\n'
    assert solve('4\n1 2 1\n1 2 3 4\n') == '4\n'
    assert solve('4\n1 2 3\n4 1 2 4\n') == '4\n'
    assert solve('5\n1 2 1 4\n1 1 1 2 2\n') == '2\n'
    assert solve('3\n1 2\n2 1 1\n') == '2\n'
    assert solve('4\n1 1 1\n3 1 3 1\n') == '3\n'
    assert solve('4\n1 1 2\n4 1 4 1\n') == '2\n'
    assert solve('4\n1 2 2\n3 1 2 3\n') == '4\n'
    assert solve('3\n1 1\n1 2 2\n') == '3\n'
    print('OK')

if __name__ == '__main__':
    main()
