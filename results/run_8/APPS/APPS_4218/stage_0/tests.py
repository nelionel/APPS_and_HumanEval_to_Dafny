import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n') == '0.5000000000\n'
    assert solve('5\n') == '0.6000000000\n'
    assert solve('1\n') == '1.0000000000\n'
    assert solve('99\n') == '0.5050505051\n'
    assert solve('100\n') == '0.5000000000\n'
    assert solve('98\n') == '0.5000000000\n'
    assert solve('2\n') == '0.5000000000\n'
    assert solve('3\n') == '0.6666666667\n'
    assert solve('11\n') == '0.5454545455\n'
    assert solve('73\n') == '0.5068493151\n'
    assert solve('64\n') == '0.5000000000\n'
    assert solve('13\n') == '0.5384615385\n'
    assert solve('91\n') == '0.5054945055\n'
    assert solve('90\n') == '0.5000000000\n'
    assert solve('96\n') == '0.5000000000\n'
    print('OK')

if __name__ == '__main__':
    main()
