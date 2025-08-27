import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7 4\n') == '3\n'
    assert solve('6 2\n') == '2\n'
    assert solve('3 0\n') == '1\n'
    assert solve('2 2\n') == '0\n'
    assert solve('9 1\n') == '1\n'
    assert solve('2 0\n') == '1\n'
    assert solve('543 110\n') == '110\n'
    assert solve('924 576\n') == '348\n'
    assert solve('1000 972\n') == '28\n'
    assert solve('846 0\n') == '1\n'
    assert solve('806 100\n') == '100\n'
    assert solve('268 121\n') == '121\n'
    assert solve('729 501\n') == '228\n'
    assert solve('190 34\n') == '34\n'
    assert solve('571 402\n') == '169\n'
    assert solve('469 217\n') == '217\n'
    assert solve('930 307\n') == '307\n'
    assert solve('829 124\n') == '124\n'
    assert solve('210 208\n') == '2\n'
    assert solve('109 63\n') == '46\n'
    print('OK')

if __name__ == '__main__':
    main()
