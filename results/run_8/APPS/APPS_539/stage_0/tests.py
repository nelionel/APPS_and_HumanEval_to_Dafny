import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\n') == '1\n'
    assert solve('10\n') == '2\n'
    assert solve('3\n') == '0\n'
    assert solve('4\n') == '0\n'
    assert solve('5\n') == '0\n'
    assert solve('2500\n') == '700393\n'
    assert solve('952\n') == '118547\n'
    assert solve('88\n') == '536\n'
    assert solve('1216\n') == '160822\n'
    assert solve('2140\n') == '614785\n'
    assert solve('564\n') == '35087\n'
    assert solve('1488\n') == '239580\n'
    assert solve('116\n') == '1332\n'
    assert solve('1040\n') == '145820\n'
    assert solve('1965\n') == '545494\n'
    assert solve('593\n') == '36605\n'
    assert solve('779\n') == '63500\n'
    assert solve('1703\n') == '352045\n'
    assert solve('331\n') == '9877\n'
    assert solve('1051\n') == '145985\n'
    print('OK')

if __name__ == '__main__':
    main()
