import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1\n') == '20'
    assert solve('2\n') == '680'
    assert solve('3\n') == '19340'
    assert solve('4\n') == '529040'
    assert solve('5\n') == '14332100'
    assert solve('7\n') == '459529590'
    assert solve('10\n') == '848178170'
    assert solve('14\n') == '356372551'
    assert solve('58000\n') == '66667472'
    assert solve('6\n') == '387302840'
    assert solve('8\n') == '423769706'
    assert solve('9\n') == '557078005'
    assert solve('15\n') == '83420839'
    assert solve('20\n') == '208683407'
    assert solve('22\n') == '695178405'
    assert solve('48\n') == '974152357'
    assert solve('74\n') == '972015869'
    assert solve('100\n') == '364994225'
    assert solve('866\n') == '363347020'
    assert solve('1673\n') == '112069243'
    print('OK')

if __name__ == '__main__':
    main()
