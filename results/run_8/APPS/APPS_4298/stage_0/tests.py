import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6 2\n') == '2\n'
    assert solve('14 3\n') == '2\n'
    assert solve('20 4\n') == '3\n'
    assert solve('15 2\n') == '3\n'
    assert solve('5 6\n') == '1\n'
    assert solve('20 2\n') == '4\n'
    assert solve('17 8\n') == '1\n'
    assert solve('15 3\n') == '3\n'
    assert solve('17 4\n') == '2\n'
    assert solve('20 1\n') == '7\n'
    assert solve('1 20\n') == '1\n'
    assert solve('2 1\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
