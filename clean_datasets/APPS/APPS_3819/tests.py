import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n0 2 0\n3 0 1\n') == '2'
    assert solve('3\n0 2 0\n1 0 3\n') == '4'
    assert solve('11\n0 0 0 5 0 0 0 4 0 0 11\n9 2 6 0 8 1 7 0 3 0 10\n') == '18'
    assert solve('8\n0 0 0 0 0 0 0 0\n7 8 1 2 3 4 5 6\n') == '11'
    assert solve('8\n0 0 0 0 4 5 7 8\n0 6 0 0 0 1 2 3\n') == '5'
    assert solve('8\n0 0 0 0 0 0 7 8\n0 1 2 3 4 5 0 6\n') == '11'
    assert solve('1\n1\n0\n') == '1'
    assert solve('1\n0\n1\n') == '0'
    assert solve('2\n0 2\n0 1\n') == '1'
    assert solve('2\n0 1\n0 2\n') == '3'
    assert solve('2\n0 0\n2 1\n') == '4'
    assert solve('2\n0 0\n1 2\n') == '0'
    assert solve('3\n0 0 0\n2 3 1\n') == '6'
    assert solve('3\n0 0 0\n3 1 2\n') == '5'
    assert solve('3\n3 0 0\n0 1 2\n') == '1'
    assert solve('3\n0 3 0\n0 1 2\n') == '1'
    assert solve('3\n0 0 1\n2 0 3\n') == '4'
    assert solve('5\n0 0 0 0 0\n1 2 3 5 4\n') == '7'
    assert solve('5\n0 0 0 0 0\n4 1 2 3 5\n') == '7'
    assert solve('5\n0 0 0 4 0\n0 1 2 3 5\n') == '7'
    print('OK')

if __name__ == '__main__':
    main()
