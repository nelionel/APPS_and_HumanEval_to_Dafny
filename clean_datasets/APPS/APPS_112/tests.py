import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n0 1 2 3 4 5\n6 7 8 9 0 1\n2 3 4 5 6 7\n') == '87'
    assert solve('3\n0 1 3 5 6 8\n1 2 4 5 7 8\n2 3 4 6 7 9\n') == '98'
    assert solve('3\n0 1 2 3 4 5\n0 1 2 3 4 5\n0 1 2 3 4 5\n') == '5'
    assert solve('3\n1 2 3 7 8 9\n9 8 7 1 2 3\n7 9 2 3 1 8\n') == '3'
    assert solve('1\n5 2 2 5 6 7\n') == '0'
    assert solve('1\n7 6 5 8 9 0\n') == '0'
    assert solve('1\n2 5 9 6 7 9\n') == '0'
    assert solve('1\n6 3 1 9 4 9\n') == '1'
    assert solve('1\n1 9 8 3 7 8\n') == '1'
    assert solve('2\n1 7 2 0 4 3\n5 2 3 6 1 0\n') == '7'
    assert solve('2\n6 0 1 7 2 9\n1 3 4 6 7 0\n') == '4'
    assert solve('2\n8 6 4 1 2 0\n7 8 5 3 2 1\n') == '8'
    assert solve('2\n0 8 6 2 1 3\n5 2 7 1 0 9\n') == '3'
    assert solve('2\n0 9 5 7 6 2\n8 6 2 7 1 4\n') == '2'
    assert solve('3\n5 0 7 6 2 1\n2 7 4 6 1 9\n0 2 6 1 7 5\n') == '2'
    assert solve('3\n0 6 2 9 5 4\n3 8 0 1 6 9\n6 9 0 1 5 2\n') == '6'
    assert solve('3\n5 6 2 9 3 5\n5 4 1 5 9 8\n4 4 2 0 3 5\n') == '6'
    assert solve('3\n0 1 9 1 0 8\n9 9 3 5 6 2\n9 3 9 9 7 3\n') == '3'
    assert solve('3\n2 5 7 4 2 7\n1 5 5 9 0 3\n8 2 0 1 5 1\n') == '5'
    assert solve('1\n4 6 9 8 2 7\n') == '0'
    print('OK')

if __name__ == '__main__':
    main()
