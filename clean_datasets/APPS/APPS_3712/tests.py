import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n1 2 2 4 3\n') == '2\n'
    assert solve('3\n4 1 1\n') == '2\n'
    assert solve('4\n0 3 0 4\n') == '0\n'
    assert solve('5\n4 4 3 3 1\n') == '1\n'
    assert solve('5\n4 3 4 2 4\n') == '1\n'
    assert solve('10\n2 1 2 3 4 1 3 4 4 4\n') == '2\n'
    assert solve('10\n2 3 3 1 3 1 3 2 2 4\n') == '3\n'
    assert solve('120\n1 1 1 1 1 1 1 4 4 1 1 1 1 1 1 1 2 1 1 1 1 1 2 1 1 1 4 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 3 1 4 1 1 4 1 1 1 1 3 1 1 1 1 1 1 1 1 1 1 0 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 4 1 1 1 1 1 1 1 1 1 2 4 1 1 3 1 1 1 2 1 0 3 1 1 1 2 1 4 1 1 1 1 1 1 1 1 1 1\n') == '69\n'
    assert solve('10\n2 4 1 3 1 2 2 2 2 2\n') == '5\n'
    assert solve('10\n3 4 2 2 1 1 3 1 1 2\n') == '4\n'
    assert solve('20\n4 1 4 4 2 1 4 3 2 3 1 1 2 2 2 4 4 2 4 2\n') == '6\n'
    assert solve('20\n4 3 4 2 1 1 3 1 4 2 1 4 3 3 4 3 1 1 1 3\n') == '6\n'
    assert solve('20\n4 1 1 1 4 2 3 3 2 1 1 4 4 3 1 1 2 4 2 3\n') == '6\n'
    assert solve('20\n4 4 2 4 3 2 3 1 4 1 1 4 1 4 3 4 4 3 3 3\n') == '4\n'
    assert solve('20\n4 2 3 3 1 3 2 3 1 4 4 4 2 1 4 2 1 3 4 4\n') == '4\n'
    assert solve('23\n2 3 1 1 1 1 4 3 2 2 3 3 4 1 4 2 4 1 4 2 3 1 1\n') == '7\n'
    assert solve('27\n0 2 4 1 4 2 1 2 3 4 2 4 1 2 3 2 3 2 2 1 0 4 3 0 3 0 1\n') == '7\n'
    assert solve('28\n2 0 4 2 3 4 1 1 4 3 0 3 0 3 2 3 2 4 1 2 4 3 3 3 0 1 0 1\n') == '5\n'
    assert solve('24\n4 2 4 3 1 3 4 1 3 4 2 4 0 2 3 4 1 1 4 3 1 2 2 4\n') == '5\n'
    assert solve('19\n2 4 4 2 0 0 1 4 1 0 2 2 4 2 0 1 1 1 4\n') == '5\n'
    print('OK')

if __name__ == '__main__':
    main()
