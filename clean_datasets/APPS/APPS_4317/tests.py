import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('-13 3\n') == '-10\n'
    assert solve('1 -33\n') == '34\n'
    assert solve('13 3\n') == '39\n'
    assert solve('36 80\n') == '2880\n'
    assert solve('50 -24\n') == '74\n'
    assert solve('-76 39\n') == '-37\n'
    assert solve('-96 -16\n') == '1536\n'
    assert solve('91 0\n') == '91\n'
    assert solve('0 15\n') == '15\n'
    assert solve('0 0\n') == '0\n'
    assert solve('100 100\n') == '10000\n'
    assert solve('10 1\n') == '11\n'
    print('OK')

if __name__ == '__main__':
    main()
