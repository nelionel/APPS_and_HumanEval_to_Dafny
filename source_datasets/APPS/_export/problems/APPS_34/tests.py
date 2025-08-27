import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 2 3\n') == '1\n'
    assert solve('4 7 10\n') == '3\n'
    assert solve('100 100 100\n') == '2\n'
    assert solve('10 100 3\n') == '3\n'
    assert solve('2 9 29\n') == '9\n'
    assert solve('4 6 10\n') == '3\n'
    assert solve('3 70 58\n') == '35\n'
    assert solve('5 7 10\n') == '3\n'
    assert solve('5 30 22\n') == '10\n'
    assert solve('5 5 6\n') == '2\n'
    assert solve('2 4 3\n') == '3\n'
    assert solve('10 10 31\n') == '3\n'
    assert solve('2 1 1\n') == '1\n'
    assert solve('10 98 99\n') == '19\n'
    assert solve('4 10 16\n') == '5\n'
    assert solve('11 4 8\n') == '1\n'
    assert solve('5 10 14\n') == '4\n'
    assert solve('6 7 35\n') == '7\n'
    assert solve('5 6 7\n') == '2\n'
    assert solve('4 15 3\n') == '3\n'
    print('OK')

if __name__ == '__main__':
    main()
