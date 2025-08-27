import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7\n2 2 2 1 1 2 2\n') == '4\n'
    assert solve('6\n1 2 1 2 1 2\n') == '2\n'
    assert solve('9\n2 2 1 1 1 2 2 2 2\n') == '6\n'
    assert solve('2\n1 2\n') == '2\n'
    assert solve('2\n2 1\n') == '2\n'
    assert solve('6\n1 2 2 1 1 2\n') == '4\n'
    assert solve('3\n1 1 2\n') == '2\n'
    assert solve('3\n2 1 1\n') == '2\n'
    assert solve('4\n2 1 2 2\n') == '2\n'
    assert solve('4\n1 2 1 2\n') == '2\n'
    assert solve('4\n1 1 2 1\n') == '2\n'
    assert solve('4\n2 1 1 1\n') == '2\n'
    assert solve('5\n2 1 1 1 1\n') == '2\n'
    assert solve('10\n2 2 1 1 1 2 1 1 2 2\n') == '4\n'
    assert solve('100\n1 2 2 1 2 2 1 1 2 2 1 2 2 2 2 2 1 1 2 2 2 1 1 1 1 2 2 1 1 2 1 1 2 1 1 1 1 2 2 2 2 2 2 1 1 2 2 1 1 1 1 2 1 2 2 2 1 2 2 1 2 1 1 1 1 1 2 1 2 2 1 1 2 2 1 2 2 1 1 2 2 2 1 2 2 2 2 2 2 1 1 2 2 2 2 1 2 2 2 1\n') == '8\n'
    assert solve('100\n2 2 2 2 2 2 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1\n') == '54\n'
    assert solve('100\n1 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 1 1 1 1 2 2 2 2 2 2 2 2 1 1 1 1 1 1 1 2 2 2 2 2 2 2 2 2 2 2 2 1 1 1 1 1 2 2 2 2 2 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 2 2 2 2 2 2 2 1 1 1 1 1 1 1 1 1\n') == '14\n'
    assert solve('8\n1 1 1 1 1 2 2 2\n') == '6\n'
    assert solve('5\n1 1 1 2 2\n') == '4\n'
    print('OK')

if __name__ == '__main__':
    main()
