import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n') == '1\n'
    assert solve('13\n') == '78\n'
    assert solve('1\n') == '0\n'
    assert solve('1000000000\n') == '499999999500000000\n'
    assert solve('999999999\n') == '499999998500000001\n'
    assert solve('999999998\n') == '499999997500000003\n'
    assert solve('3\n') == '3\n'
    assert solve('4\n') == '6\n'
    assert solve('5\n') == '10\n'
    assert solve('569\n') == '161596\n'
    assert solve('902\n') == '406351\n'
    assert solve('55\n') == '1485\n'
    assert solve('234679769\n') == '27537296871606796\n'
    assert solve('160767\n') == '12922933761\n'
    assert solve('106\n') == '5565\n'
    print('OK')

if __name__ == '__main__':
    main()
