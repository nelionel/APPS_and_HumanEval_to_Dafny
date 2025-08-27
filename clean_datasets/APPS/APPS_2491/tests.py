import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 3\n1 2 4\n2 3 3\n1 3 5\n') == '7\n'
    assert solve('2 2\n1 2 1\n2 1 1\n') == 'inf\n'
    assert solve('6 5\n1 2 -1000000000\n2 3 -1000000000\n3 4 -1000000000\n4 5 -1000000000\n5 6 -1000000000\n') == '-5000000000\n'
    print('OK')

if __name__ == '__main__':
    main()
