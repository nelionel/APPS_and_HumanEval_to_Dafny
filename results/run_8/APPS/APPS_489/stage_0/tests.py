import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n1 1 1 1\n') == '4\n'
    assert solve('5\n1 3 2 3 4\n') == '2\n'
    assert solve('6\n1 3 3 1 3 2\n') == '1\n'
    assert solve('3\n1000000000 1000000000 1000000000\n') == '1\n'
    assert solve('4\n1 1 2 2\n') == '2\n'
    assert solve('3\n1 3 1\n') == '1\n'
    assert solve('11\n1 2 2 2 2 2 2 2 2 2 2\n') == '45\n'
    assert solve('5\n1 2 2 2 2\n') == '6\n'
    assert solve('6\n1 2 2 3 3 4\n') == '1\n'
    assert solve('8\n1 1 2 2 2 3 3 3\n') == '3\n'
    assert solve('6\n1 2 2 2 2 3\n') == '6\n'
    assert solve('3\n1 2 2\n') == '1\n'
    assert solve('6\n1 2 2 2 3 3\n') == '3\n'
    assert solve('6\n1 2 2 2 2 2\n') == '10\n'
    assert solve('4\n1 2 2 2\n') == '3\n'
    assert solve('5\n1 2 3 2 3\n') == '1\n'
    assert solve('6\n2 2 3 3 3 3\n') == '4\n'
    assert solve('6\n1 2 2 2 5 6\n') == '3\n'
    assert solve('10\n1 2 2 2 2 2 2 2 2 2\n') == '36\n'
    assert solve('3\n2 1 2\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
