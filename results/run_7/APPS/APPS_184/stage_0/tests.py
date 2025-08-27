import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 4 2\n') == '6\n'
    assert solve('5 5 5\n') == '14\n'
    assert solve('0 2 0\n') == '0\n'
    assert solve('30 70 34\n') == '128\n'
    assert solve('89 32 24\n') == '112\n'
    assert solve('89 44 77\n') == '210\n'
    assert solve('0 0 0\n') == '0\n'
    assert solve('100 100 100\n') == '300\n'
    assert solve('1 1 1\n') == '2\n'
    assert solve('30 70 35\n') == '130\n'
    assert solve('89 44 76\n') == '208\n'
    assert solve('0 100 100\n') == '200\n'
    assert solve('100 0 100\n') == '200\n'
    assert solve('100 1 100\n') == '200\n'
    assert solve('1 100 100\n') == '200\n'
    assert solve('100 100 0\n') == '200\n'
    assert solve('100 100 1\n') == '200\n'
    assert solve('1 2 1\n') == '4\n'
    assert solve('0 0 100\n') == '100\n'
    assert solve('0 100 0\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
