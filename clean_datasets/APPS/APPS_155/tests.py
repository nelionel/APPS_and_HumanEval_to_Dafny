import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 3 0\n') == '1 1\n'
    assert solve('4 3 11\n') == '1 2\n'
    assert solve('4 3 7\n') == '3 2\n'
    assert solve('1000000000 2 1999999999\n') == '1 2\n'
    assert solve('1000000000 1000000000 999999999999999999\n') == '1 2\n'
    assert solve('1000000000 1000000000 999999999\n') == '1000000000 1\n'
    assert solve('1000000000 1000000000 2000000500\n') == '999999999 999999499\n'
    assert solve('2 2 2\n') == '2 2\n'
    assert solve('28 3 1\n') == '2 1\n'
    assert solve('2 3 3\n') == '2 3\n'
    assert solve('4 6 8\n') == '4 6\n'
    assert solve('6 6 18\n') == '4 4\n'
    assert solve('4 3 8\n') == '2 2\n'
    assert solve('4 3 4\n') == '4 2\n'
    assert solve('4 4 10\n') == '2 2\n'
    assert solve('4 5 4\n') == '4 2\n'
    assert solve('4 3 9\n') == '2 3\n'
    assert solve('4 3 6\n') == '3 3\n'
    assert solve('4 5 5\n') == '4 3\n'
    assert solve('6 4 8\n') == '6 4\n'
    print('OK')

if __name__ == '__main__':
    main()
