import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6 4 3\n') == '1\n'
    assert solve('8 3 9\n') == '4\n'
    assert solve('12 3 7\n') == '0\n'
    assert solve('16 5 15\n') == '4\n'
    assert solve('10 1 20\n') == '11\n'
    assert solve('9 7 6\n') == '4\n'
    assert solve('20 1 19\n') == '0\n'
    assert solve('8 6 2\n') == '0\n'
    assert solve('19 5 13\n') == '0\n'
    assert solve('11 3 2\n') == '0\n'
    assert solve('1 1 20\n') == '20\n'
    assert solve('7 7 5\n') == '5\n'
    assert solve('20 20 20\n') == '20\n'
    print('OK')

if __name__ == '__main__':
    main()
