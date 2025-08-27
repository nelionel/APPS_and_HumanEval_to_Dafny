import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n2 4\n4 1\n3 1\n') == '1'
    assert solve('3\n1 2\n1 3\n') == '-1'
    assert solve('10\n7 1\n8 4\n8 10\n4 7\n6 5\n9 3\n3 5\n2 10\n2 5\n') == '4'
    assert solve('2\n1 2\n') == '0'
    assert solve('1\n') == '-1'
    assert solve('4\n1 2\n1 3\n1 4\n') == '0'
    print('OK')

if __name__ == '__main__':
    main()
