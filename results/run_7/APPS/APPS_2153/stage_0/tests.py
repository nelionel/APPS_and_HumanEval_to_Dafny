import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n1 3 1 4 5\n') == '3'
    assert solve('4\n4 2 2 4\n') == '1'
    assert solve('2\n1 1\n') == '1'
    assert solve('5\n100 1 100 1 100\n') == '2'
    assert solve('4\n2 3 4 2\n') == '1'
    assert solve('4\n2 1 3 3\n') == '2'
    assert solve('5\n1 5 5 1 4\n') == '2'
    print('OK')

if __name__ == '__main__':
    main()
