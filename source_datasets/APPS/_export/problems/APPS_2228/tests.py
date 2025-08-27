import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 5\n2 4\n5 6\n') == '2 2\n'
    assert solve('4\n3 4\n4 5\n4 6\n8 10\n') == '4 2\n'
    assert solve('1\n1 1000000000\n') == '1 1\n'
    assert solve('1\n1 2\n') == '1 1\n'
    assert solve('3\n1 2\n2 4\n2 4\n') == '2 2\n'
    assert solve('1\n125 126\n') == '125 1\n'
    print('OK')

if __name__ == '__main__':
    main()
