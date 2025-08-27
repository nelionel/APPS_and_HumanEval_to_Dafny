import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 2 6\n2 1\n2 2\n3 1 1 1\n3 2 2 2\n3 1 2 8\n3 2 1 8\n') == '8 2 \n1 8 \n'
    assert solve('3 3 2\n1 2\n3 2 2 5\n') == '0 0 0 \n0 0 5 \n0 0 0 \n'
    assert solve('5 5 1\n1 5\n') == '0 0 0 0 0 \n0 0 0 0 0 \n0 0 0 0 0 \n0 0 0 0 0 \n0 0 0 0 0 \n'
    assert solve('1 1 3\n1 1\n2 1\n3 1 1 1000000000\n') == '1000000000 \n'
    assert solve('1 1 3\n1 1\n2 1\n3 1 1 -1000000000\n') == '-1000000000 \n'
    assert solve('2 2 6\n2 1\n2 2\n3 1 1 -1\n3 2 2 -1\n3 1 2 -1\n3 2 1 -1\n') == '-1 -1 \n-1 -1 \n'
    assert solve('1 4 5\n1 1\n3 1 1 1\n3 1 2 2\n3 1 3 3\n3 1 4 4\n') == '4 1 2 3 \n'
    assert solve('4 2 5\n2 1\n3 1 1 5\n3 2 1 6\n3 3 1 7\n3 4 1 9\n') == '9 0 \n5 0 \n6 0 \n7 0 \n'
    assert solve('3 10 2\n1 2\n3 2 7 5\n') == '0 0 0 0 0 0 0 0 0 0 \n0 0 0 0 0 0 0 5 0 0 \n0 0 0 0 0 0 0 0 0 0 \n'
    assert solve('1 2 2\n1 1\n3 1 2 15\n') == '15 0 \n'
    print('OK')

if __name__ == '__main__':
    main()
