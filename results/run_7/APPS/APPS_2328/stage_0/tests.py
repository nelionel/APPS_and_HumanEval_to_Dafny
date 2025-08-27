import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n3 2\n1 2 5\n2 1\n1 1000000000\n1 0\n4\n') == '3\n500000000\n4\n'
    assert solve('1\n2 1\n5 65\n') == '35\n'
    assert solve('1\n2 1\n5 55\n') == '30\n'
    assert solve('1\n4 2\n5 45 55 65\n') == '55\n'
    print('OK')

if __name__ == '__main__':
    main()
