import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n2 4 4 3\n') == '4\n3\n3\n4\n'
    assert solve('2\n1 2\n') == '2\n1\n'
    assert solve('6\n5 5 4 4 3 3\n') == '4\n4\n4\n4\n4\n4\n'
    print('OK')

if __name__ == '__main__':
    main()
