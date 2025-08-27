import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 2\n0 1 0\n') == '333333336'
    assert solve('5 1\n1 1 1 0 0\n') == '0'
    assert solve('6 4\n1 0 0 1 1 0\n') == '968493834'
    assert solve('3 2\n1 1 1\n') == '1'
    assert solve('5 2\n1 1 1 0 0\n') == '280000002'
    assert solve('6 4\n0 0 1 1 1 1\n') == '163140742'
    assert solve('100 1000000000\n0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0\n') == '1'
    assert solve('7 723\n1 0 1 1 0 0 1\n') == '943432053'
    assert solve('6 1000000000\n1 1 1 1 1 1\n') == '1'
    assert solve('20 100\n0 1 1 1 0 0 1 1 1 1 1 1 1 0 0 1 1 1 1 0\n') == '95756105'
    assert solve('10 10\n1 0 1 0 1 0 1 0 1 0\n') == '335596758'
    assert solve('100 1000000000\n1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1\n') == '1'
    assert solve('2 1\n0 1\n') == '0'
    assert solve('6 10101010\n0 0 0 1 1 1\n') == '335257169'
    assert solve('2 1\n1 0\n') == '1'
    assert solve('62 424941031\n1 0 1 0 1 1 1 0 0 0 0 0 0 1 0 1 0 1 0 0 0 0 1 1 0 0 0 1 0 1 1 0 1 1 0 0 1 0 0 0 0 0 1 0 0 1 0 1 1 0 1 1 0 1 0 1 1 1 1 0 0 1\n') == '207127441'
    assert solve('95 205\n1 1 0 0 1 1 1 1 1 0 0 0 0 1 0 1 0 1 1 1 0 1 1 1 1 1 0 1 0 0 0 1 0 0 0 1 0 0 1 0 1 0 1 0 1 0 0 1 0 1 0 0 0 0 1 0 1 0 0 0 0 1 1 0 1 0 0 0 0 0 1 1 0 1 0 1 0 1 1 1 1 1 1 0 1 1 1 0 1 0 0 1 1 1 1\n') == '563696530'
    assert solve('2 1\n1 1\n') == '1'
    assert solve('2 1\n0 0\n') == '1'
    assert solve('6 50550505\n1 1 1 1 1 0\n') == '975985364'
    print('OK')

if __name__ == '__main__':
    main()
