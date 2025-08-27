import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 4\n5 2\n2 1\n') == '2\n'
    assert solve('1 5\n2 3\n') == '1\n'
    assert solve('2 5\n2 1\n1 3\n') == '0\n'
    assert solve('1 2\n1000000000 1\n') == '500000000\n'
    assert solve('1 5\n999999999 1\n') == '200000000\n'
    assert solve('1 5\n2 2\n') == '0\n'
    assert solve('1 5\n5 0\n') == '1\n'
    assert solve('4 8\n11 5\n1 4\n1 4\n1 6\n') == '4\n'
    assert solve('3 9\n8 1\n6 3\n6 3\n') == '3\n'
    assert solve('3 5\n1 5\n5 0\n3 1\n') == '2\n'
    assert solve('3 5\n2 2\n1 1\n4 1\n') == '1\n'
    assert solve('3 5\n0 4\n4 2\n0 0\n') == '2\n'
    assert solve('3 5\n1 8\n8 0\n0 8\n') == '4\n'
    assert solve('3 5\n1 1\n0 2\n7 1\n') == '1\n'
    assert solve('3 5\n2 3\n0 3\n6 1\n') == '2\n'
    assert solve('3 4\n7 0\n0 3\n3 3\n') == '4\n'
    assert solve('3 6\n5 4\n2 1\n3 3\n') == '3\n'
    assert solve('3 9\n7 2\n0 0\n5 5\n') == '2\n'
    assert solve('3 10\n2 8\n2 8\n0 1\n') == '2\n'
    assert solve('4 7\n4 3\n2 5\n2 5\n2 5\n') == '4\n'
    print('OK')

if __name__ == '__main__':
    main()
