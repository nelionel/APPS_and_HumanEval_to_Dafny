import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n5\n1 2 3 4 5\n3\n1 2 2\n4\n1 1 1 1\n') == '3\n2\n1\n'
    assert solve('1\n2\n777 1\n') == '389\n'
    assert solve('1\n1\n2441139\n') == '2441139\n'
    assert solve('3\n5\n1 2 3 4 5\n3\n1 2 3\n2\n777 778\n') == '3\n2\n778\n'
    assert solve('1\n2\n777 778\n') == '778\n'
    print('OK')

if __name__ == '__main__':
    main()
