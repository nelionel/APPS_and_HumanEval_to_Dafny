import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 2\n1 2\n2 3\n') == 'POSSIBLE\n'
    assert solve('4 3\n1 2\n2 3\n3 4\n') == 'IMPOSSIBLE\n'
    assert solve('100000 1\n1 99999\n') == 'IMPOSSIBLE\n'
    assert solve('5 5\n1 3\n4 5\n2 3\n2 4\n1 4\n') == 'POSSIBLE\n'
    print('OK')

if __name__ == '__main__':
    main()
