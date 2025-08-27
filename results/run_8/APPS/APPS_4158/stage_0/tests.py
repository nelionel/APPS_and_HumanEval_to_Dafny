import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\n3 5 4 7 10 12\n') == '3\n3 4 5 \n'
    assert solve('5\n-1 2 5 8 11\n') == '1\n-1 \n'
    assert solve('1\n42\n') == '1\n42 \n'
    assert solve('3\n0 -536870912 536870912\n') == '3\n-536870912 0 536870912 \n'
    assert solve('2\n536870912 -536870912\n') == '2\n-536870912 536870912 \n'
    assert solve('3\n1 2 3\n') == '3\n1 2 3 \n'
    assert solve('4\n1 2 3 8\n') == '3\n1 2 3 \n'
    assert solve('2\n1 2\n') == '2\n1 2 \n'
    assert solve('3\n0 1 2\n') == '3\n0 1 2 \n'
    assert solve('2\n-3 -2\n') == '2\n-3 -2 \n'
    assert solve('2\n-4 -2\n') == '2\n-4 -2 \n'
    assert solve('2\n2 1\n') == '2\n1 2 \n'
    assert solve('1\n1\n') == '1\n1 \n'
    assert solve('3\n0 2 6\n') == '2\n0 2 \n'
    assert solve('3\n2 4 8\n') == '2\n2 4 \n'
    assert solve('2\n1 0\n') == '2\n0 1 \n'
    assert solve('3\n5 6 7\n') == '3\n5 6 7 \n'
    assert solve('3\n-1 1 0\n') == '3\n-1 0 1 \n'
    print('OK')

if __name__ == '__main__':
    main()
