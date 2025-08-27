import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('8314\n') == '2\n'
    assert solve('625\n') == '0\n'
    assert solve('333\n') == '-1\n'
    assert solve('1881388645\n') == '6\n'
    assert solve('1059472069\n') == '3\n'
    assert solve('1354124829\n') == '4\n'
    assert solve('149723943\n') == '4\n'
    assert solve('101\n') == '2\n'
    assert solve('1999967841\n') == '0\n'
    assert solve('2000000000\n') == '-1\n'
    assert solve('1999431225\n') == '0\n'
    assert solve('30\n') == '-1\n'
    assert solve('1000\n') == '1\n'
    assert solve('3081\n') == '2\n'
    assert solve('10\n') == '1\n'
    assert solve('2003064\n') == '3\n'
    assert solve('701\n') == '2\n'
    assert solve('1234567891\n') == '4\n'
    assert solve('10625\n') == '2\n'
    assert solve('13579\n') == '4\n'
    print('OK')

if __name__ == '__main__':
    main()
