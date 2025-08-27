import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6 1\n5 6 7 8 10 2\n3 5 6 7 1 10\n') == '35\n'
    assert solve('4 0\n5 3 2 2\n13 8 5 1\n') == '1\n'
    assert solve('5 0\n1 1 1 1 1\n10 10 10 10 10\n') == '0\n'
    assert solve('5 1\n1 1 1 1 1\n10 10 10 10 10\n') == '0\n'
    assert solve('4 2\n1 1 1 1\n10 10 10 10\n') == '0\n'
    assert solve('4 2\n1 2 4 8\n1 5 3 5\n') == '14\n'
    assert solve('4 2\n1 2 4 8\n5 1 3 5\n') == '14\n'
    assert solve('4 2\n1 2 4 8\n5 3 1 5\n') == '14\n'
    assert solve('4 2\n1 2 4 8\n6 5 3 1\n') == '12\n'
    assert solve('4 3\n1 1 1 1\n10 10 10 10\n') == '0\n'
    assert solve('4 3\n1 2 4 8\n1 5 3 5\n') == '14\n'
    assert solve('4 3\n1 2 4 8\n5 1 3 5\n') == '14\n'
    assert solve('4 3\n1 2 4 8\n5 3 1 5\n') == '14\n'
    assert solve('4 3\n1 2 4 8\n6 5 3 1\n') == '12\n'
    assert solve('4 1\n2 5 2 1\n101 2 101 100\n') == '7\n'
    assert solve('5 1\n1 2 2 2 1\n1 101 101 101 100\n') == '6\n'
    assert solve('4 2\n1 2 4 8\n17 15 16 1\n') == '7\n'
    assert solve('4 3\n1 2 4 8\n17 15 16 1\n') == '7\n'
    assert solve('4 1\n3 2 3 4\n8 1 2 8\n') == '9\n'
    assert solve('5 1\n3 2 3 4 5\n8 1 2 8 8\n') == '14\n'
    print('OK')

if __name__ == '__main__':
    main()
