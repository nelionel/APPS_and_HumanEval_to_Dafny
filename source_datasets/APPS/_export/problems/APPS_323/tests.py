import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 3\n') == '6\n'
    assert solve('10 399603090\n') == '3628800\n'
    assert solve('6 973151934\n') == '720\n'
    assert solve('2 841668075\n') == '2\n'
    assert solve('7 415216919\n') == '5040\n'
    assert solve('3 283733059\n') == '6\n'
    assert solve('11 562314608\n') == '39916800\n'
    assert solve('3 990639260\n') == '6\n'
    assert solve('11 859155400\n') == '39916800\n'
    assert solve('1 1\n') == '1\n'
    assert solve('5 3\n') == '6\n'
    assert solve('1 4\n') == '1\n'
    assert solve('5 4\n') == '24\n'
    assert solve('1 12\n') == '1\n'
    assert solve('9 7\n') == '5040\n'
    assert solve('2 3\n') == '2\n'
    assert solve('6 11\n') == '720\n'
    assert solve('6 7\n') == '720\n'
    assert solve('11 11\n') == '39916800\n'
    assert solve('4 999832660\n') == '24\n'
    print('OK')

if __name__ == '__main__':
    main()
