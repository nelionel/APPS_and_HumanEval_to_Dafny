import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('30020 3\n') == '1\n'
    assert solve('100 9\n') == '2\n'
    assert solve('10203049 2\n') == '3\n'
    assert solve('0 1\n') == '0\n'
    assert solve('0 9\n') == '0\n'
    assert solve('100 2\n') == '0\n'
    assert solve('102030404 2\n') == '2\n'
    assert solve('1000999999 3\n') == '6\n'
    assert solve('12000000 4\n') == '0\n'
    assert solve('1090090090 5\n') == '2\n'
    assert solve('10 1\n') == '0\n'
    assert solve('10 2\n') == '1\n'
    assert solve('10 9\n') == '1\n'
    assert solve('100 1\n') == '0\n'
    assert solve('100 3\n') == '2\n'
    assert solve('101010110 3\n') == '3\n'
    assert solve('101010110 1\n') == '0\n'
    assert solve('101010110 2\n') == '2\n'
    assert solve('101010110 4\n') == '4\n'
    assert solve('101010110 5\n') == '8\n'
    print('OK')

if __name__ == '__main__':
    main()
