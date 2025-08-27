import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 5\n2 2 2 3 2\n0 0 0 1 0\n1 1 1 2 1\n') == '4\nrow 1\nrow 1\ncol 4\nrow 3\n'
    assert solve('3 3\n0 0 0\n0 1 0\n0 0 0\n') == '-1\n'
    assert solve('3 3\n1 1 1\n1 1 1\n1 1 1\n') == '3\nrow 1\nrow 2\nrow 3\n'
    assert solve('3 5\n2 4 2 2 3\n0 2 0 0 1\n1 3 1 1 2\n') == '6\nrow 1\nrow 1\ncol 2\ncol 2\ncol 5\nrow 3\n'
    assert solve('3 5\n0 0 0 0 0\n0 0 0 0 0\n0 0 0 0 1\n') == '-1\n'
    assert solve('1 1\n0\n') == '0\n'
    assert solve('10 10\n1 1 1 1 1 1 1 1 1 1\n1 1 1 1 1 1 1 1 1 1\n1 1 1 1 1 1 1 1 1 1\n1 1 1 1 1 1 1 1 1 1\n0 0 0 0 0 0 0 0 0 0\n1 1 1 1 1 1 1 1 1 1\n1 1 1 1 1 1 1 1 1 1\n1 1 1 1 1 1 1 1 1 1\n1 1 1 1 1 1 1 1 1 1\n1 1 1 1 1 1 1 1 1 1\n') == '9\nrow 1\nrow 2\nrow 3\nrow 4\nrow 6\nrow 7\nrow 8\nrow 9\nrow 10\n'
    assert solve('10 10\n1 1 1 1 1 1 0 1 1 1\n1 1 1 1 1 1 0 1 1 1\n1 1 1 1 1 1 0 1 1 1\n1 1 1 1 1 1 0 1 1 1\n1 1 1 1 1 1 0 1 1 1\n1 1 1 1 1 1 0 1 1 1\n1 1 1 1 1 1 0 1 1 1\n1 1 1 1 1 1 0 1 1 1\n1 1 1 1 1 1 0 1 1 1\n1 1 1 1 1 1 0 1 1 1\n') == '9\ncol 1\ncol 2\ncol 3\ncol 4\ncol 5\ncol 6\ncol 8\ncol 9\ncol 10\n'
    assert solve('5 3\n2 2 2\n2 2 2\n2 2 2\n1 1 1\n2 2 2\n') == '7\ncol 1\ncol 2\ncol 3\nrow 1\nrow 2\nrow 3\nrow 5\n'
    assert solve('3 5\n2 2 2 1 2\n2 2 2 1 2\n2 2 2 1 2\n') == '7\nrow 1\nrow 2\nrow 3\ncol 1\ncol 2\ncol 3\ncol 5\n'
    assert solve('1 100\n0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0\n') == '0\n'
    assert solve('100 1\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n0\n') == '0\n'
    assert solve('1 100\n1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1\n') == '1\nrow 1\n'
    assert solve('100 1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n') == '1\ncol 1\n'
    assert solve('2 1\n1\n1\n') == '1\ncol 1\n'
    assert solve('4 3\n1 1 1\n1 1 1\n1 1 1\n1 1 1\n') == '3\ncol 1\ncol 2\ncol 3\n'
    assert solve('2 1\n2\n2\n') == '2\ncol 1\ncol 1\n'
    assert solve('3 2\n1 1\n1 1\n1 1\n') == '2\ncol 1\ncol 2\n'
    assert solve('2 1\n1\n2\n') == '2\ncol 1\nrow 2\n'
    assert solve('2 3\n1 1 1\n1 1 1\n') == '2\nrow 1\nrow 2\n'
    print('OK')

if __name__ == '__main__':
    main()
