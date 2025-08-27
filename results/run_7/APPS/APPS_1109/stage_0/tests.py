import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6 2\n2 1 2 2 2 1\n') == '1\n'
    assert solve('8 4\n1 1 2 1 1 1 2 1\n') == '0\n'
    assert solve('9 3\n2 1 1 1 2 1 1 1 2\n') == '3\n'
    assert solve('1 1\n2\n') == '0\n'
    assert solve('2 1\n1 1\n') == '0\n'
    assert solve('2 2\n2 2\n') == '0\n'
    assert solve('100 1\n1 2 1 2 2 2 2 2 2 2 1 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 1 2 2 2 2 2 2 2 2 1 2 1 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 1 2 2 2 2 2 2 2 2 2 1 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2\n') == '8\n'
    assert solve('2 1\n1 2\n') == '1\n'
    assert solve('2 2\n2 1\n') == '0\n'
    assert solve('3 1\n2 1 2\n') == '1\n'
    assert solve('3 3\n1 2 1\n') == '0\n'
    assert solve('4 2\n2 1 2 2\n') == '1\n'
    assert solve('10 2\n2 2 2 1 1 2 2 2 2 1\n') == '3\n'
    assert solve('10 5\n2 2 1 2 1 1 2 1 1 1\n') == '2\n'
    assert solve('20 4\n2 2 1 2 2 2 1 2 2 2 1 2 2 2 1 2 2 2 1 2\n') == '0\n'
    assert solve('20 5\n2 2 1 1 1 2 1 1 1 1 2 2 1 1 2 2 2 1 1 2\n') == '3\n'
    assert solve('20 10\n1 2 2 2 2 1 1 1 2 1 1 2 2 2 2 1 2 2 2 1\n') == '2\n'
    assert solve('100 2\n2 2 1 2 1 2 1 2 1 2 1 2 1 2 2 2 1 2 1 2 1 2 1 2 1 2 1 2 1 2 1 2 1 2 1 2 1 2 1 2 1 2 1 2 1 2 2 2 1 2 1 2 1 2 1 2 1 2 1 2 1 2 1 2 1 2 1 2 1 2 1 2 1 2 1 1 1 2 1 2 1 1 1 2 1 2 1 2 1 2 1 2 1 2 1 2 1 2 1 2\n') == '5\n'
    assert solve('100 4\n1 2 1 1 1 2 1 1 1 2 1 1 1 2 1 1 1 2 2 2 1 2 1 1 1 1 1 1 1 2 1 1 1 2 1 1 1 2 1 1 1 2 2 1 1 1 1 1 1 2 1 1 1 1 1 1 1 2 1 1 1 2 1 1 1 2 1 1 1 2 1 1 1 2 1 1 1 2 2 1 1 2 1 1 1 2 1 2 1 2 1 1 1 2 1 1 1 2 1 1\n') == '8\n'
    assert solve('100 5\n2 2 2 2 2 2 2 2 2 2 2 1 2 2 2 2 2 1 2 1 2 1 2 2 2 2 2 2 1 2 1 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 2 1 2 2 2 2 2 2 2 2 2 2 1 2 2 2 2 1 2 2 2 2 2 1 2 1 2 2 2 2 1 2 2 2 1 1 2 1 2 2 2 2 2 2 2 1 2 2 2\n') == '16\n'
    print('OK')

if __name__ == '__main__':
    main()
