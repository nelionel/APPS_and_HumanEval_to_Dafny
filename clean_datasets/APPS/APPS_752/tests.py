import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\nXS\nXS\nM\nXL\nS\nXS\n') == '2\n'
    assert solve('2\nXXXL\nXXL\nXXL\nXXXS\n') == '1\n'
    assert solve('2\nM\nXS\nXS\nM\n') == '0\n'
    assert solve('1\nXXXL\nXXXL\n') == '0\n'
    assert solve('1\nM\nM\n') == '0\n'
    assert solve('4\nS\nL\nXXS\nXXS\nM\nL\nXXS\nXXL\n') == '2\n'
    assert solve('5\nXS\nXXXS\nL\nXS\nM\nXL\nS\nXS\nM\nXXXL\n') == '3\n'
    assert solve('1\nS\nM\n') == '1\n'
    assert solve('26\nS\nL\nM\nL\nS\nXXXS\nXXXS\nM\nXXXS\nXXXS\nM\nXXS\nM\nXXXL\nM\nXL\nXXXL\nXXXS\nXXL\nL\nM\nM\nL\nXL\nXS\nXXL\nXS\nXXXS\nXL\nXXXL\nXXXL\nL\nL\nXXXS\nL\nL\nXXL\nXXXS\nL\nM\nM\nXXL\nS\nL\nXXL\nXXXS\nL\nS\nL\nL\nXL\nXXXL\n') == '7\n'
    assert solve('43\nL\nXXXL\nM\nXS\nL\nXXL\nS\nL\nM\nXXXL\nXXS\nS\nXS\nS\nXS\nXL\nXXL\nXXL\nXS\nXXS\nXXL\nL\nXXXL\nL\nL\nXXL\nXXL\nM\nXXXS\nM\nXXL\nXXXS\nXXXL\nXXS\nL\nL\nXS\nL\nXS\nXS\nL\nXXL\nM\nXXXL\nXXL\nXXL\nXL\nL\nXS\nM\nXL\nXXXS\nXXXS\nS\nXXL\nXXXL\nXXL\nXS\nXXS\nL\nS\nXXXS\nXL\nL\nXL\nXXXS\nM\nL\nXXL\nL\nXL\nM\nM\nL\nXXS\nS\nXXS\nXS\nXXL\nL\nM\nS\nL\nXXS\nXXS\nM\n') == '10\n'
    assert solve('5\nXXXL\nXXL\nXL\nL\nM\nXXXS\nXXS\nXS\nS\nM\n') == '4\n'
    assert solve('1\nL\nM\n') == '1\n'
    assert solve('2\nL\nS\nS\nM\n') == '1\n'
    assert solve('13\nS\nM\nL\nS\nL\nL\nXL\nS\nXL\nXXL\nXL\nXXL\nM\nM\nXS\nM\nXXL\nL\nM\nXXS\nXS\nM\nS\nS\nXS\nL\n') == '6\n'
    assert solve('14\nXXL\nS\nS\nXXXL\nXL\nXXXS\nXS\nS\nS\nXL\nM\nXXXS\nM\nS\nL\nXXS\nXXXS\nS\nL\nXL\nL\nXXXL\nXS\nXL\nS\nM\nS\nXXXS\n') == '4\n'
    assert solve('2\nL\nM\nS\nL\n') == '1\n'
    assert solve('9\nM\nXXL\nXL\nL\nS\nXS\nXXL\nXL\nXXS\nS\nXXL\nXS\nXS\nS\nXXL\nXL\nXXS\nM\n') == '2\n'
    assert solve('6\nM\nXXS\nXXL\nXXL\nL\nL\nXXS\nXXL\nS\nXXS\nL\nL\n') == '2\n'
    assert solve('1\nL\nS\n') == '1\n'
    assert solve('11\nM\nS\nS\nXXXS\nS\nXXXS\nM\nM\nL\nXXXL\nXL\nXXXL\nM\nM\nL\nXXXS\nXXXS\nL\nM\nL\nM\nXS\n') == '4\n'
    print('OK')

if __name__ == '__main__':
    main()
