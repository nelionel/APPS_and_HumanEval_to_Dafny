import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 1\n0 3 2 1\n') == '4\n'
    assert solve('6 0\n200 100 100 100 200 200\n') == '6\n'
    assert solve('2 0\n1 1\n') == '1\n'
    assert solve('2 0\n0 0\n') == '1\n'
    assert solve('2 0\n10000 10000\n') == '1\n'
    assert solve('2 0\n0 10000\n') == '0\n'
    assert solve('2 1\n0 1\n') == '1\n'
    assert solve('2 1\n0 2\n') == '1\n'
    assert solve('3 1\n0 1 2\n') == '2\n'
    assert solve('3 2\n0 3 3\n') == '2\n'
    assert solve('3 2\n3 3 3\n') == '0\n'
    assert solve('10 0\n1 1 1 1 1 1 1 1 1 1\n') == '45\n'
    assert solve('100 14\n8192 8192 8192 8192 8191 8192 8192 8192 8192 8192 8191 8191 8191 8192 8191 8191 8191 8192 8192 8192 8192 8192 8191 8191 8191 8192 8191 8192 8192 8192 8192 8192 8192 8191 8191 8192 8192 8191 8191 8192 8192 8192 8191 8191 8192 8191 8191 8191 8191 8191 8191 8192 8191 8191 8192 8191 8191 8192 8192 8191 8192 8192 8192 8192 8192 8192 8192 8191 8192 8192 8192 8191 8191 8192 8192 8192 8191 8192 8192 8192 8192 8192 8191 8192 8192 8191 8192 8192 8192 8192 8191 8192 8191 8191 8192 8191 8192 8192 8191 8191\n') == '2400\n'
    print('OK')

if __name__ == '__main__':
    main()
