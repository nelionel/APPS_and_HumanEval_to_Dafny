import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n1 3 2 1 2\n') == '3\n'
    assert solve('6\n2 1 2 2 4 1\n') == '2\n'
    assert solve('1\n0\n') == '0\n'
    assert solve('1\n200000\n') == '200000\n'
    assert solve('2\n2018 2017\n') == '2018\n'
    assert solve('5\n100 1000 1000 1000 1000\n') == '100\n'
    assert solve('8\n200000 1 200000 1 200000 1 200000 2\n') == '1\n'
    assert solve('5\n20000 1 2 3 4\n') == '20000\n'
    assert solve('2\n200000 1\n') == '200000\n'
    assert solve('3\n2 100 2\n') == '100\n'
    assert solve('2\n10 1\n') == '10\n'
    assert solve('11\n1 1 1 1 1 1 1 1 1 1 1\n') == '1\n'
    assert solve('3\n5 5 5\n') == '5\n'
    assert solve('2\n5 1\n') == '5\n'
    print('OK')

if __name__ == '__main__':
    main()
