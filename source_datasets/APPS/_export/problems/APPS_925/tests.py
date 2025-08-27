import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('89\n') == '2\n'
    assert solve('00\n') == '4\n'
    assert solve('73\n') == '15\n'
    assert solve('08\n') == '2\n'
    assert solve('26\n') == '4\n'
    assert solve('49\n') == '6\n'
    assert solve('88\n') == '1\n'
    assert solve('04\n') == '6\n'
    assert solve('60\n') == '4\n'
    assert solve('11\n') == '49\n'
    assert solve('22\n') == '4\n'
    assert solve('33\n') == '9\n'
    assert solve('44\n') == '9\n'
    assert solve('55\n') == '16\n'
    assert solve('66\n') == '4\n'
    assert solve('77\n') == '25\n'
    assert solve('88\n') == '1\n'
    assert solve('99\n') == '4\n'
    assert solve('80\n') == '2\n'
    assert solve('78\n') == '5\n'
    print('OK')

if __name__ == '__main__':
    main()
