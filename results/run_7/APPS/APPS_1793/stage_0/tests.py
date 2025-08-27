import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 1 3\n1 2 3\n1 1\n') == '3'
    assert solve('3 3 6\n1 2 3\n1 1\n') == '2'
    assert solve('1 1 10000\n10001\n') == '-1'
    assert solve('3 2 3\n1 2 3\n1 1\n') == '2'
    assert solve('6 3 100\n1 100 1 1 1 1\n1 1 2 3 3\n') == '4'
    assert solve('2 1 1\n1 1\n1\n') == '2'
    assert solve('2 100000 1000000000000000000\n1000000000 1000000000\n1\n') == '1'
    assert solve('3 3 2200000000\n1000000000 1000000000 1000000000\n1 2\n') == '2'
    assert solve('7 2 91648\n7 3 6 2 5 4 1\n1 1 1 1 3 2\n') == '4'
    assert solve('2 2 8\n8 1\n1\n') == '2'
    assert solve('1 100000 1\n1\n') == '1'
    print('OK')

if __name__ == '__main__':
    main()
