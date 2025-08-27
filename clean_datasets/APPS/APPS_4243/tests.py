import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1024\n') == '2020\n'
    assert solve('0\n') == '0\n'
    assert solve('1000000000\n') == '2000000000\n'
    assert solve('999999999\n') == '1999999495\n'
    assert solve('999999994\n') == '1999999490\n'
    assert solve('999999499\n') == '1999998495\n'
    assert solve('500\n') == '1000\n'
    assert solve('499\n') == '495\n'
    assert solve('335279264\n') == '670558260\n'
    assert solve('849598327\n') == '1699196325\n'
    assert solve('822889311\n') == '1645778310\n'
    assert solve('387\n') == '385\n'
    assert solve('228\n') == '225\n'
    assert solve('491\n') == '490\n'
    print('OK')

if __name__ == '__main__':
    main()
