import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('8\n') == '2\n'
    assert solve('2\n') == '0\n'
    assert solve('9\n') == '3\n'
    assert solve('296\n') == '98\n'
    assert solve('303\n') == '101\n'
    assert solve('807\n') == '269\n'
    assert solve('596\n') == '198\n'
    assert solve('100\n') == '33\n'
    assert solve('604\n') == '201\n'
    assert solve('1000\n') == '333\n'
    assert solve('1\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
