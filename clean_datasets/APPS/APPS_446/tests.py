import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n') == '1\n'
    assert solve('992\n') == '496\n'
    assert solve('81142\n') == '1\n'
    assert solve('76920\n') == '120\n'
    assert solve('2016\n') == '2016\n'
    assert solve('1\n') == '1\n'
    assert solve('6\n') == '6\n'
    assert solve('32640\n') == '32640\n'
    assert solve('12096\n') == '2016\n'
    assert solve('55948\n') == '1\n'
    assert solve('47262\n') == '6\n'
    assert solve('22876\n') == '28\n'
    assert solve('96120\n') == '120\n'
    assert solve('42160\n') == '496\n'
    assert solve('38304\n') == '2016\n'
    assert solve('89408\n') == '8128\n'
    assert solve('97920\n') == '32640\n'
    assert solve('55493\n') == '1\n'
    assert solve('38021\n') == '1\n'
    assert solve('21445\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
