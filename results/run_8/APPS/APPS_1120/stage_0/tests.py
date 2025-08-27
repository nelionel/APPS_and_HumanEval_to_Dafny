import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('24\n') == '5'
    assert solve('0\n') == '0'
    assert solve('3\n') == '1'
    assert solve('8\n') == '1'
    assert solve('9\n') == '1'
    assert solve('10\n') == '2'
    assert solve('31\n') == '6'
    assert solve('701\n') == '116'
    assert solve('222\n') == '39'
    assert solve('156\n') == '28'
    assert solve('12343\n') == '1778'
    assert solve('7984\n') == '1178'
    assert solve('1000000\n') == '128207'
    assert solve('1\n') == '1'
    assert solve('3\n') == '1'
    assert solve('5\n') == '1'
    assert solve('11\n') == '3'
    assert solve('77\n') == '14'
    assert solve('216\n') == '37'
    assert solve('1468\n') == '233'
    print('OK')

if __name__ == '__main__':
    main()
