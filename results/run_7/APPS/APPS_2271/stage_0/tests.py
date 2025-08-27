import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n1 2\n1 3\n1 4\n') == '3'
    assert solve('5\n1 2\n2 3\n3 4\n3 5\n') == '4'
    assert solve('2\n1 2\n') == '0'
    assert solve('3\n2 1\n3 2\n') == '1'
    assert solve('10\n5 1\n1 2\n9 3\n10 5\n6 3\n8 5\n2 7\n2 3\n9 4\n') == '11'
    print('OK')

if __name__ == '__main__':
    main()
