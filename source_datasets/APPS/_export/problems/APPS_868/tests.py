import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1\n') == '8'
    assert solve('2\n') == '4'
    assert solve('1000\n') == '6'
    assert solve('3\n') == '2'
    assert solve('4\n') == '6'
    assert solve('1000000000\n') == '6'
    assert solve('5\n') == '8'
    assert solve('6\n') == '4'
    assert solve('999999999\n') == '2'
    assert solve('1378\n') == '4'
    assert solve('13781378\n') == '4'
    assert solve('51202278\n') == '4'
    assert solve('999999998\n') == '4'
    assert solve('999999997\n') == '8'
    assert solve('12193721\n') == '8'
    assert solve('0\n') == '1'
    assert solve('989898989\n') == '8'
    assert solve('7\n') == '2'
    assert solve('8\n') == '6'
    assert solve('9\n') == '8'
    print('OK')

if __name__ == '__main__':
    main()
