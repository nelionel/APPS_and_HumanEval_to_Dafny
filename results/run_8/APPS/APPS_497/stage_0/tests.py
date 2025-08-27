import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n1 2 3 2 3\n') == '4\n'
    assert solve('3\n1 2 1\n') == '1\n'
    assert solve('7\n1 1 3 1 1 1 1\n') == '4\n'
    assert solve('10\n1 5 2 10 9 3 3 2 9 5\n') == '9\n'
    assert solve('10\n6 5 7 1 10 10 2 3 6 6\n') == '8\n'
    assert solve('10\n5 5 9 1 2 5 10 6 8 5\n') == '8\n'
    assert solve('10\n6 6 6 10 2 9 3 3 9 6\n') == '8\n'
    assert solve('10\n8 8 8 3 4 3 1 8 8 8\n') == '6\n'
    assert solve('10\n4 2 10 9 8 5 7 6 6 6\n') == '9\n'
    assert solve('4\n1 2 1 2\n') == '3\n'
    assert solve('7\n1 5 5 5 5 5 1\n') == '5\n'
    assert solve('5\n1 2 1 2 1\n') == '3\n'
    assert solve('10\n1 1 1 1 1 1 1 2 1 1\n') == '7\n'
    assert solve('5\n1 1 2 1 1\n') == '2\n'
    assert solve('5\n1 2 2 1 2\n') == '4\n'
    assert solve('6\n1 2 3 1 2 3\n') == '5\n'
    assert solve('8\n1 2 3 4 5 1 2 3\n') == '7\n'
    assert solve('20\n1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 2 1 2 1 1\n') == '17\n'
    assert solve('10\n1 1 1 1 1 1 2 1 1 1\n') == '6\n'
    assert solve('8\n1 1 8 1 1 8 1 1\n') == '5\n'
    print('OK')

if __name__ == '__main__':
    main()
