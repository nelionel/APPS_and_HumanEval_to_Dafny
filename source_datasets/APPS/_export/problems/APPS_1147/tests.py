import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 2 1\n1 3 5 7\n') == '3\n'
    assert solve('4 2 0\n5 3 1 7\n') == '4\n'
    assert solve('5 3 1\n3 3 3 3 3\n') == '25\n'
    assert solve('5 3 4\n24 13 1 24 24\n') == '4\n'
    assert solve('4 2 2\n1 3 5 7\n') == '2\n'
    assert solve('5 1 0\n10 12 14 20 30\n') == '0\n'
    assert solve('7 3 1\n3 3 6 9 12 15 18\n') == '9\n'
    assert solve('2 5 0\n3 4\n') == '3\n'
    assert solve('3 5 0\n4 4 4\n') == '9\n'
    assert solve('3 6 0\n3 4 5\n') == '6\n'
    assert solve('10 2 1\n2 2 2 2 2 2 2 1 2 1\n') == '80\n'
    assert solve('100 2 1\n1 2 2 2 1 2 1 2 2 2 2 1 2 1 1 2 1 2 2 1 1 2 1 1 2 2 1 1 2 1 2 2 2 2 2 1 1 1 2 1 2 1 2 1 2 1 2 2 1 2 2 2 1 1 1 2 2 1 1 2 2 1 1 1 1 1 1 2 2 1 1 2 2 1 2 2 1 2 1 2 2 1 2 1 1 1 2 2 1 1 2 1 2 2 1 1 2 2 2 1\n') == '5200\n'
    assert solve('1 13 1\n13\n') == '1\n'
    assert solve('2 1 1000000000\n1 1000000000\n') == '1\n'
    assert solve('2 1000000000 1\n1 1000000000\n') == '2\n'
    assert solve('1 1 1\n1\n') == '1\n'
    assert solve('5 1000000000 1\n1000000000 1 1 1 1\n') == '5\n'
    assert solve('2 1000 1000000\n1 1000000000\n') == '1\n'
    assert solve('6 2 10\n1 1 1 20 20 20\n') == '9\n'
    assert solve('1 1000000000 1\n1000000000\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
