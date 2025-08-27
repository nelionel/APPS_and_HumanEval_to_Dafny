import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 222\n') == '2\n'
    assert solve('4 190\n') == '4\n'
    assert solve('7 1\n') == '7\n'
    assert solve('10 135\n') == '6\n'
    assert solve('10 136\n') == '5\n'
    assert solve('1 1\n') == '1\n'
    assert solve('1 240\n') == '0\n'
    assert solve('10 1\n') == '9\n'
    assert solve('10 240\n') == '0\n'
    assert solve('9 240\n') == '0\n'
    assert solve('9 1\n') == '9\n'
    assert solve('9 235\n') == '1\n'
    assert solve('9 236\n') == '0\n'
    assert solve('5 225\n') == '2\n'
    assert solve('5 226\n') == '1\n'
    assert solve('4 210\n') == '3\n'
    assert solve('4 211\n') == '2\n'
    assert solve('4 191\n') == '3\n'
    assert solve('10 165\n') == '5\n'
    assert solve('10 166\n') == '4\n'
    print('OK')

if __name__ == '__main__':
    main()
