import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6 3\n1 3 5 2 5 4\n1 1 0 1 0 0\n') == '16\n'
    assert solve('5 3\n1 9999 10000 10000 10000\n0 0 0 0 0\n') == '30000\n'
    assert solve('3 3\n10 10 10\n1 1 0\n') == '30\n'
    assert solve('1 1\n423\n0\n') == '423\n'
    assert solve('6 6\n1 3 5 2 5 4\n1 1 0 1 0 0\n') == '20\n'
    assert solve('5 2\n1 2 3 4 20\n0 0 0 1 0\n') == '24\n'
    assert solve('3 1\n1 2 3\n0 0 1\n') == '5\n'
    assert solve('4 2\n4 5 6 8\n1 0 1 0\n') == '18\n'
    assert solve('6 3\n1 3 5 2 1 15\n1 1 0 1 0 0\n') == '22\n'
    assert solve('5 5\n1 2 3 4 5\n1 1 1 0 1\n') == '15\n'
    assert solve('3 3\n3 3 3\n1 0 1\n') == '9\n'
    assert solve('5 5\n500 44 3 4 50\n1 0 0 0 0\n') == '601\n'
    assert solve('2 2\n3 2\n1 0\n') == '5\n'
    assert solve('7 6\n4 9 1 7 1 8 4\n0 0 0 1 0 1 0\n') == '30\n'
    assert solve('4 3\n6 5 9 6\n1 1 0 1\n') == '26\n'
    assert solve('2 1\n3 2\n0 0\n') == '3\n'
    assert solve('1 1\n10\n0\n') == '10\n'
    assert solve('2 1\n3 2\n1 0\n') == '5\n'
    assert solve('4 2\n3 6 7 2\n0 0 1 1\n') == '18\n'
    assert solve('10 5\n3 5 9 2 5 9 3 8 8 1\n0 1 1 1 0 1 0 0 0 0\n') == '49\n'
    print('OK')

if __name__ == '__main__':
    main()
