import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 3 2\n2 1\n1 2 3\n1 2 2\n2 2 1\n') == '2 2 \n'
    assert solve('4 5 3\n1 2 3\n1 2 5\n4 2 1\n2 3 2\n1 4 4\n1 3 3\n') == '3 3 3 \n'
    assert solve('5 7 4\n1 2 3 4\n1 2 3\n5 1 4\n3 1 1\n4 2 5\n2 5 6\n2 3 3\n3 4 6\n') == '5 5 5 5 \n'
    assert solve('2 1 2\n1 2\n1 2 1000000000\n') == '1000000000 1000000000 \n'
    assert solve('3 2 2\n2 3\n1 2 2\n2 3 1\n') == '1 1 \n'
    assert solve('3 2 2\n2 3\n1 2 5\n2 3 1\n') == '1 1 \n'
    assert solve('4 4 2\n3 4\n1 2 1000000000\n2 3 1000000000\n3 1 1000000000\n3 4 1\n') == '1 1 \n'
    assert solve('3 2 2\n2 3\n1 2 1000\n2 3 1\n') == '1 1 \n'
    assert solve('4 3 2\n1 2\n1 2 1\n2 3 2\n3 4 1\n') == '1 1 \n'
    assert solve('3 2 2\n1 2\n1 2 1\n2 3 2\n') == '1 1 \n'
    assert solve('4 3 2\n1 4\n1 2 1\n2 3 3\n3 4 1\n') == '3 3 \n'
    assert solve('5 5 2\n1 2\n1 2 1\n2 3 2\n3 4 2\n4 5 2\n5 1 2\n') == '1 1 \n'
    assert solve('5 4 2\n4 5\n1 2 10\n2 3 10\n3 4 1\n3 5 1\n') == '1 1 \n'
    assert solve('3 2 2\n1 2\n1 2 10\n2 3 15\n') == '10 10 \n'
    assert solve('3 2 2\n2 3\n1 2 100\n2 3 1\n') == '1 1 \n'
    assert solve('3 2 2\n1 2\n1 2 1\n2 3 5\n') == '1 1 \n'
    assert solve('3 2 2\n1 2\n1 2 1\n2 3 4\n') == '1 1 \n'
    assert solve('4 3 2\n3 4\n1 2 2\n1 3 4\n3 4 1\n') == '1 1 \n'
    assert solve('6 5 4\n1 2 3 4\n1 2 1\n2 3 1\n3 4 1\n4 5 1\n5 6 10\n') == '1 1 1 1 \n'
    assert solve('4 3 3\n1 2 3\n1 2 5\n1 3 4\n1 4 5\n') == '5 5 5 \n'
    print('OK')

if __name__ == '__main__':
    main()
