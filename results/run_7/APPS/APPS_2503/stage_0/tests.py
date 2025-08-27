import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 3\n0 1 W\n1 2 W\n5 3 B\n5 4 B\n') == '4\n'
    assert solve('2 1000\n0 0 B\n0 1 W\n') == '2\n'
    assert solve('6 2\n1 2 B\n2 1 W\n2 2 B\n1 0 B\n0 6 W\n4 5 W\n') == '4\n'
    print('OK')

if __name__ == '__main__':
    main()
