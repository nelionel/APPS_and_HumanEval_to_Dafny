import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n4 6 9 3 6\n') == '1 3\n2 \n'
    assert solve('5\n1 3 5 7 9\n') == '1 4\n1 \n'
    assert solve('5\n2 3 5 7 11\n') == '5 0\n1 2 3 4 5 \n'
    assert solve('1\n1343\n') == '1 0\n1 \n'
    assert solve('1\n1000000\n') == '1 0\n1 \n'
    assert solve('1\n5\n') == '1 0\n1 \n'
    assert solve('1\n1\n') == '1 0\n1 \n'
    assert solve('2\n1 1000000\n') == '1 1\n1 \n'
    assert solve('2\n999999 1000000\n') == '2 0\n1 2 \n'
    print('OK')

if __name__ == '__main__':
    main()
