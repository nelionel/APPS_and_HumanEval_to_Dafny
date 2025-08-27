import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 11 3\n0 1\n1 1\n') == '3'
    assert solve('0 5 2\n') == '2'
    assert solve('1 3 2\n1 2\n') == '0'
    assert solve('1 3 2\n1 1\n') == '0'
    assert solve('0 1000000000 1000000000\n') == '1'
    assert solve('1 1000000000 1\n0 1000000000\n') == '0'
    assert solve('0 1 1\n') == '1'
    assert solve('2 10 3\n0 1\n9 1\n') == '2'
    assert solve('1 1 1\n0 1\n') == '0'
    assert solve('0 1000000000 500000000\n') == '2'
    assert solve('0 1000000000 1\n') == '1000000000'
    assert solve('1 2 1\n1 1\n') == '1'
    assert solve('1 10 5\n5 2\n') == '1'
    assert solve('3 21 3\n3 3\n9 3\n15 3\n') == '4'
    assert solve('1 5 3\n3 1\n') == '1'
    assert solve('0 1000000000 1\n') == '1000000000'
    print('OK')

if __name__ == '__main__':
    main()
