import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6 12\n') == '14\n'
    assert solve('11 14\n') == '31\n'
    assert solve('1 5\n') == '1\n'
    assert solve('3 8\n') == '5\n'
    assert solve('5 7\n') == '7\n'
    assert solve('21 21\n') == '88\n'
    assert solve('10 15\n') == '30\n'
    assert solve('1 1\n') == '0\n'
    assert solve('1 1000000\n') == '200000\n'
    assert solve('1000000 1\n') == '200000\n'
    assert solve('1000000 1000000\n') == '200000000000\n'
    assert solve('944 844\n') == '159348\n'
    assert solve('368 984\n') == '72423\n'
    assert solve('792 828\n') == '131155\n'
    assert solve('920 969\n') == '178296\n'
    assert solve('640 325\n') == '41600\n'
    assert solve('768 170\n') == '26112\n'
    assert solve('896 310\n') == '55552\n'
    assert solve('320 154\n') == '9856\n'
    assert solve('744 999\n') == '148652\n'
    print('OK')

if __name__ == '__main__':
    main()
