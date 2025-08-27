import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('9\n') == '504\n'
    assert solve('7\n') == '210\n'
    assert solve('1\n') == '1\n'
    assert solve('5\n') == '60\n'
    assert solve('6\n') == '60\n'
    assert solve('33\n') == '32736\n'
    assert solve('21\n') == '7980\n'
    assert solve('2\n') == '2\n'
    assert solve('41\n') == '63960\n'
    assert solve('29\n') == '21924\n'
    assert solve('117\n') == '1560780\n'
    assert solve('149\n') == '3241644\n'
    assert solve('733\n') == '392222436\n'
    assert solve('925\n') == '788888100\n'
    assert solve('509\n') == '131096004\n'
    assert solve('829\n') == '567662724\n'
    assert solve('117\n') == '1560780\n'
    assert solve('605\n') == '220348260\n'
    assert solve('245\n') == '14526540\n'
    assert solve('925\n') == '788888100\n'
    print('OK')

if __name__ == '__main__':
    main()
