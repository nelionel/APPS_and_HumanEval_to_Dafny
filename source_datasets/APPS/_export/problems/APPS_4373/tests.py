import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n3 1 4 1\n') == '3\n'
    assert solve('3\n1 1 1\n') == '1\n'
    assert solve('5\n1 1 1 2 2\n') == '2\n'
    assert solve('3\n100 100 100\n') == '3\n'
    assert solve('1\n2\n') == '1\n'
    assert solve('2\n2 3\n') == '2\n'
    assert solve('3\n10 10 10\n') == '3\n'
    assert solve('3\n5 6 7\n') == '3\n'
    assert solve('5\n200000 200000 200000 200000 200000\n') == '5\n'
    print('OK')

if __name__ == '__main__':
    main()
