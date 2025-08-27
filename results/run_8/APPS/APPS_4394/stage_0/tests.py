import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('8 10\n1 2 1\n2 3 2\n2 4 5\n1 4 2\n6 3 3\n6 1 3\n3 5 2\n3 7 1\n4 8 1\n6 2 4\n') == '1\n'
    assert solve('4 3\n2 1 3\n4 3 4\n2 4 1\n') == '0\n'
    assert solve('3 3\n1 2 1\n2 3 2\n1 3 3\n') == '0\n'
    assert solve('3 3\n1 2 1\n2 3 3\n1 3 3\n') == '1\n'
    assert solve('1 0\n') == '0\n'
    assert solve('5 6\n1 2 2\n2 3 1\n4 5 3\n2 4 2\n1 4 2\n1 5 3\n') == '2\n'
    assert solve('4 4\n1 2 3\n2 3 4\n3 4 3\n4 1 4\n') == '1\n'
    assert solve('6 7\n1 2 1\n2 3 1\n3 4 1\n4 5 1\n5 1 2\n2 6 2\n3 6 2\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
