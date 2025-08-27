import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 2 5\n1 2 3 1\n') == '12\n'
    assert solve('1 9 10\n1\n') == '1\n'
    assert solve('3 2 10\n1 2 1\n') == '0\n'
    assert solve('1 10 10\n1\n') == '0\n'
    assert solve('1 1000000000 1000000000\n100000\n') == '0\n'
    assert solve('2 4 1\n1 1\n') == '2\n'
    assert solve('5 3 2\n1 1 2 1 1\n') == '7\n'
    assert solve('5 3 3\n1 2 2 1 1\n') == '0\n'
    assert solve('10 5 1000000000\n1 1 1 2 2 1 2 2 2 2\n') == '10000000000\n'
    assert solve('5 2 4\n1 2 3 2 1\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
