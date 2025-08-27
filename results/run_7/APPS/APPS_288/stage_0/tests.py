import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n') == '1\n'
    assert solve('3\n') == '2\n'
    assert solve('4\n') == '2\n'
    assert solve('10\n') == '4\n'
    assert solve('1000\n') == '14\n'
    assert solve('2500\n') == '15\n'
    assert solve('690000\n') == '27\n'
    assert solve('3000000000\n') == '45\n'
    assert solve('123456789123456789\n') == '81\n'
    assert solve('5\n') == '3\n'
    assert solve('143\n') == '9\n'
    assert solve('144\n') == '10\n'
    assert solve('145\n') == '10\n'
    assert solve('232\n') == '10\n'
    assert solve('233\n') == '11\n'
    assert solve('234\n') == '11\n'
    assert solve('679891637638612257\n') == '84\n'
    assert solve('679891637638612258\n') == '85\n'
    assert solve('679891637638612259\n') == '85\n'
    assert solve('1000000000000000000\n') == '85\n'
    print('OK')

if __name__ == '__main__':
    main()
