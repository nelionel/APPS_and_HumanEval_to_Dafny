import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n2 4 8 3 6\n') == '1 2\n'
    assert solve('5\n5 2 11 3 7\n') == '2 4\n'
    assert solve('6\n2 5 10 1 10 2\n') == '1 4\n'
    assert solve('2\n1 1\n') == '1 2\n'
    assert solve('2\n10000000 9999999\n') == '1 2\n'
    assert solve('4\n21 23 26 28\n') == '1 4\n'
    assert solve('2\n7 2\n') == '1 2\n'
    assert solve('2\n6 7\n') == '1 2\n'
    assert solve('2\n4 4\n') == '1 2\n'
    assert solve('2\n8 8\n') == '1 2\n'
    assert solve('2\n6 5\n') == '1 2\n'
    assert solve('3\n3 4 3\n') == '1 3\n'
    assert solve('3\n8 8 6\n') == '1 2\n'
    assert solve('3\n7 4 7\n') == '1 3\n'
    assert solve('3\n8 6 7\n') == '1 2\n'
    assert solve('3\n6 7 8\n') == '1 3\n'
    assert solve('4\n8 6 8 1\n') == '2 4\n'
    assert solve('4\n6 4 4 7\n') == '2 3\n'
    assert solve('4\n7 3 3 4\n') == '2 3\n'
    assert solve('4\n7 7 6 7\n') == '1 2\n'
    print('OK')

if __name__ == '__main__':
    main()
