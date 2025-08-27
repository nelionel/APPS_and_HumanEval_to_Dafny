import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('13\n') == '1\n'
    assert solve('927\n') == '1\n'
    assert solve('48\n') == '0\n'
    assert solve('10\n') == '0\n'
    assert solve('999\n') == '1\n'
    assert solve('142\n') == '0\n'
    assert solve('309\n') == '1\n'
    assert solve('572\n') == '0\n'
    assert solve('835\n') == '1\n'
    assert solve('990\n') == '0\n'
    assert solve('168\n') == '0\n'
    assert solve('431\n') == '1\n'
    assert solve('694\n') == '0\n'
    assert solve('957\n') == '1\n'
    assert solve('932\n') == '0\n'
    assert solve('207\n') == '1\n'
    assert solve('470\n') == '0\n'
    assert solve('636\n') == '0\n'
    assert solve('899\n') == '1\n'
    assert solve('174\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
