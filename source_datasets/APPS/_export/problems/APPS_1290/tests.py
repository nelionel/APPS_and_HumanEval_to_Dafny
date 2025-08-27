import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 9\n1 1 2 2 2 3 1 2 3\n') == '2\n'
    assert solve('1 7\n1 1 1 1 1 1 1\n') == '7\n'
    assert solve('1 1\n1\n') == '1\n'
    assert solve('3 5\n1 1 1 2 3\n') == '1\n'
    assert solve('4 6\n4 4 4 4 4 4\n') == '0\n'
    assert solve('4 6\n2 3 4 4 4 4\n') == '0\n'
    assert solve('3 12\n1 1 1 1 2 2 2 2 3 3 3 3\n') == '4\n'
    assert solve('8 8\n2 2 3 4 5 6 7 8\n') == '0\n'
    assert solve('100 1\n50\n') == '0\n'
    assert solve('2 1\n2\n') == '0\n'
    assert solve('2 1\n1\n') == '0\n'
    assert solve('2 4\n1 2 1 1\n') == '1\n'
    assert solve('3 4\n3 2 2 2\n') == '0\n'
    assert solve('2 2\n2 2\n') == '0\n'
    assert solve('2 5\n2 1 1 2 1\n') == '2\n'
    assert solve('15 3\n13 14 15\n') == '0\n'
    assert solve('4 9\n1 2 3 1 2 3 1 2 3\n') == '0\n'
    assert solve('100 3\n1 2 3\n') == '0\n'
    assert solve('1000 10\n999 999 998 34 454 546 343 35 34 1000\n') == '0\n'
    assert solve('4 2\n1 2\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
