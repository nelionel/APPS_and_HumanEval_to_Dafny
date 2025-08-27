import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('10\n') == '10\n'
    assert solve('123\n') == '113\n'
    assert solve('1\n') == '1\n'
    assert solve('2\n') == '2\n'
    assert solve('1000\n') == '352\n'
    assert solve('1000000000\n') == '40744\n'
    assert solve('999999999\n') == '40743\n'
    assert solve('999999998\n') == '40742\n'
    assert solve('999999997\n') == '40741\n'
    assert solve('909090901\n') == '38532\n'
    assert solve('142498040\n') == '21671\n'
    assert solve('603356456\n') == '31623\n'
    assert solve('64214872\n') == '15759\n'
    assert solve('820040584\n') == '36407\n'
    assert solve('442198\n') == '3071\n'
    assert solve('784262\n') == '4079\n'
    assert solve('642678\n') == '3615\n'
    assert solve('468390\n') == '3223\n'
    assert solve('326806\n') == '2759\n'
    assert solve('940\n') == '331\n'
    print('OK')

if __name__ == '__main__':
    main()
