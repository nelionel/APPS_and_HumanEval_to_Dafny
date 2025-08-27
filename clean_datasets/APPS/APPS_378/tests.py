import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('117 3\n') == '9\n'
    assert solve('237 7\n') == '1\n'
    assert solve('15 2\n') == '2\n'
    assert solve('1 1\n') == '1\n'
    assert solve('1 9\n') == '9\n'
    assert solve('1000 3\n') == '1\n'
    assert solve('1000 1\n') == '1\n'
    assert solve('1000 9\n') == '1\n'
    assert solve('1 2\n') == '2\n'
    assert solve('999 9\n') == '1\n'
    assert solve('999 8\n') == '2\n'
    assert solve('105 6\n') == '2\n'
    assert solve('403 9\n') == '3\n'
    assert solve('546 4\n') == '4\n'
    assert solve('228 9\n') == '5\n'
    assert solve('57 2\n') == '6\n'
    assert solve('437 9\n') == '7\n'
    assert solve('997 6\n') == '8\n'
    assert solve('109 1\n') == '9\n'
    assert solve('998 9\n') == '5\n'
    print('OK')

if __name__ == '__main__':
    main()
