import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n5\n1 2 3 4 5\n7\n3 2 4 5 1 6 7\n') == '0\n2\n'
    assert solve('4\n6\n1 5 3 4 2 6\n6\n5 1 3 4 2 6\n6\n1 5 3 4 6 2\n6\n5 1 3 4 6 2\n') == '2\n2\n2\n2\n'
    assert solve('3\n3\n1 2 3\n4\n3 1 2 4\n7\n6 4 1 7 3 5 2\n') == '0\n1\n1\n'
    assert solve('3\n6\n6 2 5 1 4 3\n6\n3 5 1 4 2 6\n2\n1 2\n') == '2\n2\n0\n'
    assert solve('1\n2\n1 2\n') == '0\n'
    assert solve('1\n7\n3 2 4 1 7 6 5\n') == '2\n'
    assert solve('1\n4\n2 1 3 4\n') == '1\n'
    assert solve('1\n5\n1 3 4 2 5\n') == '1\n'
    assert solve('1\n6\n3 2 1 6 5 4\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
