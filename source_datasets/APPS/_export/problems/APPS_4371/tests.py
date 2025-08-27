import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1234567876\n') == '34\n'
    assert solve('35753\n') == '0\n'
    assert solve('1111111111\n') == '642\n'
    assert solve('7521\n') == '1\n'
    assert solve('6945248811\n') == '58\n'
    assert solve('51531976\n') == '222\n'
    assert solve('2432423234\n') == '321\n'
    assert solve('8889998899\n') == '135\n'
    assert solve('123456789\n') == '36\n'
    assert solve('5775755775\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
