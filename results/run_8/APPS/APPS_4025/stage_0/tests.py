import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 1 1\n') == '4\n'
    assert solve('3 2 2\n') == '7\n'
    assert solve('1 100 1\n') == '3\n'
    assert solve('30 20 10\n') == '39\n'
    assert solve('700000000 200000000 300000000\n') == '700000003\n'
    assert solve('300000000 700000000 400000000\n') == '700000002\n'
    assert solve('500000000 200000000 700000000\n') == '700000003\n'
    assert solve('700000000 700000000 700000000\n') == '1633333336\n'
    assert solve('92 54 80\n') == '192\n'
    assert solve('97 46 46\n') == '163\n'
    assert solve('13 77 34\n') == '33\n'
    assert solve('4 1 2\n') == '6\n'
    assert solve('1009859 14748096 15475634\n') == '2356339\n'
    assert solve('2 100 100\n') == '6\n'
    assert solve('200 2 3\n') == '9\n'
    assert solve('2 8 9\n') == '6\n'
    assert solve('201 4 5\n') == '16\n'
    assert solve('3 1 4\n') == '6\n'
    assert solve('202 4 5\n') == '16\n'
    assert solve('205 2 4\n') == '10\n'
    print('OK')

if __name__ == '__main__':
    main()
