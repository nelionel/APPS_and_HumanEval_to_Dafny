import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6 5\n1 3 8 14 19 20\n') == '3'
    assert solve('6 1\n1 3 5 7 9 10\n') == '2'
    assert solve('1 1\n1000000000\n') == '1'
    assert solve('5 5\n1 7 12 13 14\n') == '4'
    assert solve('2 1000000000\n1 1000000000\n') == '2'
    assert solve('3 5\n1 10 20\n') == '1'
    assert solve('3 10\n1 2 3\n') == '3'
    assert solve('2 1\n1 100\n') == '1'
    assert solve('3 1\n1 2 10\n') == '1'
    assert solve('2 1\n1 2\n') == '2'
    print('OK')

if __name__ == '__main__':
    main()
