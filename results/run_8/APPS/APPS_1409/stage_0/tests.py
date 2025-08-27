import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 2\n0 4 5 1 0\n') == '1\n'
    assert solve('6 4\n0 1 2 3 4 5\n') == '0\n'
    assert solve('6 5\n0 0 0 0 0 0\n') == '2\n'
    assert solve('3 4\n0 1 0\n') == '1\n'
    assert solve('3 4\n0 2 0\n') == '0\n'
    assert solve('6 5\n0 0 0 0 0 0\n') == '2\n'
    assert solve('12 2\n0 1 2 3 4 0 1 2 3 4 0 1\n') == '3\n'
    assert solve('15 2\n0 1 2 3 4 0 1 2 3 4 0 1 2 3 4\n') == '4\n'
    assert solve('13 1\n5 0 5 0 1 5 0 4 1 1 1 4 1\n') == '3\n'
    assert solve('20 1\n5 0 4 2 2 3 2 1 2 4 1 3 5 5 5 4 4 1 3 0\n') == '5\n'
    assert solve('20 2\n1 4 5 1 3 4 0 5 0 3 3 0 4 0 0 1 4 2 0 4\n') == '4\n'
    assert solve('20 2\n1 4 5 1 3 4 0 5 0 3 3 0 4 0 0 1 4 2 0 4\n') == '4\n'
    assert solve('20 2\n1 4 5 1 3 4 0 5 0 3 3 0 4 0 0 1 4 2 0 4\n') == '4\n'
    assert solve('20 2\n1 4 5 1 3 4 0 5 0 3 3 0 4 0 0 1 4 2 0 4\n') == '4\n'
    assert solve('6 3\n4 4 4 4 4 4\n') == '0\n'
    assert solve('1 4\n1\n') == '0\n'
    assert solve('1 1\n0\n') == '0\n'
    assert solve('2 3\n0 0\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
