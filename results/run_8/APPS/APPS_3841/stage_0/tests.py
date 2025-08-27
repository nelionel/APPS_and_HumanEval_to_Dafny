import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('46 2\n') == '7\n0 1 0 0 1 1 1\n'
    assert solve('2018 214\n') == '3\n92 205 1\n'
    assert solve('4 2\n') == '3\n0 0 1\n'
    assert solve('5 2\n') == '3\n1 0 1\n'
    assert solve('10 3\n') == '3\n1 0 1\n'
    assert solve('250 1958\n') == '1\n250\n'
    assert solve('1000000000000000000 2000\n') == '7\n0 0 0 0 500 1969 1\n'
    assert solve('1 2\n') == '1\n1\n'
    assert solve('2 2\n') == '3\n0 1 1\n'
    assert solve('3 2\n') == '3\n1 1 1\n'
    assert solve('6 2\n') == '5\n0 1 0 1 1\n'
    assert solve('7 2\n') == '5\n1 1 0 1 1\n'
    assert solve('8 2\n') == '5\n0 0 0 1 1\n'
    assert solve('9 2\n') == '5\n1 0 0 1 1\n'
    assert solve('10 2\n') == '5\n0 1 1 1 1\n'
    assert solve('1 3\n') == '1\n1\n'
    assert solve('2 3\n') == '1\n2\n'
    assert solve('3 3\n') == '3\n0 2 1\n'
    assert solve('4 3\n') == '3\n1 2 1\n'
    assert solve('5 3\n') == '3\n2 2 1\n'
    print('OK')

if __name__ == '__main__':
    main()
