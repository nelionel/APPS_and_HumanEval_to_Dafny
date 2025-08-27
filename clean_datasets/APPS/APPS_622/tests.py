import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 2\n') == '2'
    assert solve('4 8\n') == '4'
    assert solve('5 27\n') == '1'
    assert solve('7 44\n') == '3'
    assert solve('15 18432\n') == '12'
    assert solve('20 259676\n') == '3'
    assert solve('30 671088640\n') == '28'
    assert solve('38 137438953472\n') == '38'
    assert solve('1 1\n') == '1'
    assert solve('3 3\n') == '1'
    assert solve('4 12\n') == '3'
    assert solve('8 224\n') == '6'
    assert solve('13 1368\n') == '4'
    assert solve('16 49152\n') == '15'
    assert solve('19 1024\n') == '11'
    assert solve('24 15204352\n') == '20'
    assert solve('27 6586544\n') == '5'
    assert solve('31 536870912\n') == '30'
    assert solve('38 94489280512\n') == '34'
    assert solve('42 215268308020\n') == '3'
    print('OK')

if __name__ == '__main__':
    main()
