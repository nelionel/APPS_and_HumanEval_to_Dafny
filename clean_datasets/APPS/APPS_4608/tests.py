import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n3\n1\n2\n') == '2\n'
    assert solve('4\n3\n4\n1\n2\n') == '-1\n'
    assert solve('5\n3\n3\n4\n2\n4\n') == '3\n'
    print('OK')

if __name__ == '__main__':
    main()
