import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n2 1 3\n3 3 6\n99995 9998900031 9998900031\n') == '1 2 1 \n1 3 2 3 \n1 \n'
    assert solve('1\n4 13 13\n') == '1 \n'
    assert solve('10\n2 1 3\n2 1 3\n2 1 3\n2 1 3\n2 1 3\n2 1 3\n2 1 3\n2 1 3\n2 1 3\n2 1 3\n') == '1 2 1 \n1 2 1 \n1 2 1 \n1 2 1 \n1 2 1 \n1 2 1 \n1 2 1 \n1 2 1 \n1 2 1 \n1 2 1 \n'
    assert solve('1\n4 12 13\n') == '4 1 \n'
    assert solve('5\n3 7 7\n4 13 13\n5 21 21\n6 31 31\n7 42 43\n') == '1 \n1 \n1 \n1 \n7 1 \n'
    assert solve('1\n5 4 4\n') == '3 \n'
    assert solve('1\n3 1 1\n') == '1 \n'
    assert solve('1\n3 7 7\n') == '1 \n'
    assert solve('1\n2 2 3\n') == '2 1 \n'
    print('OK')

if __name__ == '__main__':
    main()
