import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n5 0 0 2 4\n') == '5 3 1 2 4 \n'
    assert solve('7\n7 0 0 1 4 0 6\n') == '7 3 2 1 4 5 6 \n'
    assert solve('7\n7 4 0 3 0 5 1\n') == '7 4 2 3 6 5 1 \n'
    assert solve('5\n2 1 0 0 0\n') == '2 1 4 5 3 \n'
    assert solve('2\n0 0\n') == '2 1 \n'
    assert solve('3\n3 0 0\n') == '3 1 2 \n'
    assert solve('3\n0 0 1\n') == '2 3 1 \n'
    assert solve('5\n2 0 1 0 3\n') == '2 4 1 5 3 \n'
    assert solve('5\n0 4 0 2 1\n') == '3 4 5 2 1 \n'
    assert solve('7\n0 1 2 3 0 4 6\n') == '5 1 2 3 7 4 6 \n'
    assert solve('5\n0 0 5 3 1\n') == '2 4 5 3 1 \n'
    assert solve('5\n0 0 0 1 2\n') == '3 5 4 1 2 \n'
    assert solve('4\n0 1 0 2\n') == '3 1 4 2 \n'
    assert solve('10\n6 3 0 0 0 5 0 4 2 1\n') == '6 3 7 9 10 5 8 4 2 1 \n'
    assert solve('5\n4 5 0 0 0\n') == '4 5 1 2 3 \n'
    assert solve('5\n5 0 0 2 1\n') == '5 3 4 2 1 \n'
    assert solve('5\n5 4 0 0 0\n') == '5 4 1 2 3 \n'
    assert solve('4\n0 0 0 0\n') == '2 3 4 1 \n'
    assert solve('5\n5 1 2 0 0\n') == '5 1 2 3 4 \n'
    assert solve('4\n3 0 0 0\n') == '3 4 1 2 \n'
    print('OK')

if __name__ == '__main__':
    main()
