import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1\n') == '1'
    assert solve('2\n') == '2'
    assert solve('16\n') == '5'
    assert solve('433494437\n') == '2'
    assert solve('10000000000\n') == '121'
    assert solve('169\n') == '3'
    assert solve('244078129\n') == '9'
    assert solve('7169516929\n') == '3'
    assert solve('2147483647\n') == '2'
    assert solve('2971215073\n') == '2'
    assert solve('3\n') == '2'
    assert solve('14\n') == '4'
    assert solve('999393068\n') == '24'
    assert solve('9749081567\n') == '4'
    assert solve('1024\n') == '11'
    assert solve('48932\n') == '12'
    assert solve('179\n') == '2'
    assert solve('58697100\n') == '324'
    assert solve('603979776\n') == '81'
    assert solve('1048576\n') == '21'
    print('OK')

if __name__ == '__main__':
    main()
