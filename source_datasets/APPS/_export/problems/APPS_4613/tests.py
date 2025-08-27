import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7 7\n1 3\n2 7\n3 4\n4 5\n4 6\n5 6\n6 7\n') == '4\n'
    assert solve('3 3\n1 2\n1 3\n2 3\n') == '0\n'
    assert solve('6 5\n1 2\n2 3\n3 4\n4 5\n5 6\n') == '5\n'
    print('OK')

if __name__ == '__main__':
    main()
