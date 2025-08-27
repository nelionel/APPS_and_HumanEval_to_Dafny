import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1\n') == '1\n'
    assert solve('2\n') == '1\n'
    assert solve('3\n') == '2\n'
    assert solve('4\n') == '3\n'
    assert solve('100\n') == '67\n'
    assert solve('101\n') == '67\n'
    assert solve('102\n') == '68\n'
    assert solve('1000000000\n') == '666666667\n'
    assert solve('5\n') == '3\n'
    assert solve('6\n') == '4\n'
    assert solve('999999999\n') == '666666666\n'
    assert solve('999999998\n') == '666666665\n'
    assert solve('999999997\n') == '666666665\n'
    assert solve('999999996\n') == '666666664\n'
    assert solve('999999995\n') == '666666663\n'
    assert solve('999999994\n') == '666666663\n'
    assert solve('999999993\n') == '666666662\n'
    assert solve('999999992\n') == '666666661\n'
    assert solve('999999991\n') == '666666661\n'
    assert solve('1000\n') == '667\n'
    print('OK')

if __name__ == '__main__':
    main()
