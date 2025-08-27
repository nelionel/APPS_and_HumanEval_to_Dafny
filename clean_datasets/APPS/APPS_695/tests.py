import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 1\n') == '0\n'
    assert solve('3 7\n') == '0\n'
    assert solve('13 10\n') == '1\n'
    assert solve('6 12\n') == '1\n'
    assert solve('14 14\n') == '0\n'
    assert solve('19 14\n') == '0\n'
    assert solve('21 18\n') == '1\n'
    assert solve('29 18\n') == '0\n'
    assert solve('0 24\n') == '0\n'
    assert solve('16 24\n') == '1\n'
    assert solve('20 28\n') == '1\n'
    assert solve('23 30\n') == '0\n'
    assert solve('23 7\n') == '1\n'
    assert solve('27 13\n') == '1\n'
    assert solve('0 13\n') == '0\n'
    assert solve('12 14\n') == '1\n'
    assert solve('21 18\n') == '1\n'
    assert solve('25 20\n') == '0\n'
    assert solve('29 24\n') == '1\n'
    assert solve('2 24\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
