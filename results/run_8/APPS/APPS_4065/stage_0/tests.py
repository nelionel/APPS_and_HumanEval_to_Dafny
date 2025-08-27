import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('10\n1 2 5 6 7 10 21 23 24 49\n') == '4\n'
    assert solve('5\n2 10 50 110 250\n') == '1\n'
    assert solve('6\n4 7 12 100 150 199\n') == '3\n'
    assert solve('1\n1000000000\n') == '1\n'
    assert solve('2\n1 2\n') == '2\n'
    assert solve('4\n1 2 4 8\n') == '4\n'
    assert solve('5\n1 2 3 4 5\n') == '5\n'
    assert solve('3\n2 4 8\n') == '3\n'
    assert solve('10\n1 2 5 11 12 24 25 26 27 28\n') == '7\n'
    assert solve('9\n1 2 3 7 8 20 21 22 23\n') == '4\n'
    assert solve('3\n10 20 40\n') == '3\n'
    assert solve('8\n2 4 6 23 60 120 200 210\n') == '4\n'
    assert solve('5\n2 4 8 16 32\n') == '5\n'
    assert solve('9\n4 6 9 12 100 150 200 400 800\n') == '5\n'
    assert solve('7\n1 3 9 27 100 200 400\n') == '3\n'
    assert solve('3\n1 2 4\n') == '3\n'
    assert solve('3\n1 2 9\n') == '2\n'
    assert solve('5\n1 2 3 4 8\n') == '5\n'
    assert solve('2\n2 3\n') == '2\n'
    assert solve('2\n99999999 1000000000\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
