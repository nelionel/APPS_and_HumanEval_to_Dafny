import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n0 1 2 1\n3 2 1 1\n') == '1 0 0 2 \n'
    assert solve('7\n2 5 1 5 3 4 3\n2 4 3 5 6 5 1\n') == '0 0 0 1 0 2 4 \n'
    assert solve('1\n0\n0\n') == '0 \n'
    assert solve('2\n0 0\n1 1\n') == '1 1 \n'
    assert solve('3\n0 1 1\n0 1 0\n') == '0 1 2 \n'
    assert solve('2\n1 1\n0 1\n') == '0 1 \n'
    assert solve('6\n0 2 1 5 1 4\n0 0 3 0 5 1\n') == '0 1 1 0 1 1 \n'
    assert solve('3\n2 0 0\n1 0 2\n') == '0 0 2 \n'
    assert solve('3\n2 0 0\n2 2 0\n') == '1 0 2 \n'
    assert solve('4\n1 2 1 1\n1 3 0 2\n') == '0 0 1 2 \n'
    assert solve('4\n1 2 3 2\n3 0 1 0\n') == '0 2 0 2 \n'
    assert solve('4\n1 1 0 3\n2 0 2 2\n') == '1 3 2 1 \n'
    assert solve('5\n2 1 3 0 4\n1 0 3 2 3\n') == '0 1 0 1 2 \n'
    assert solve('5\n1 3 1 2 3\n1 4 2 0 4\n') == '0 0 0 2 4 \n'
    assert solve('5\n1 4 2 1 3\n3 3 1 0 1\n') == '1 0 0 2 1 \n'
    assert solve('10\n6 3 0 5 4 5 5 5 8 5\n3 8 2 9 5 4 1 0 3 6\n') == '0 1 0 0 0 4 6 7 1 8 \n'
    print('OK')

if __name__ == '__main__':
    main()
