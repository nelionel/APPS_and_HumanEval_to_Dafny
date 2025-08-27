import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n12 33 45\n') == '26730'
    assert solve('2\n123 456\n') == '1115598'
    assert solve('1\n1\n') == '11'
    assert solve('5\n1000000000 1000000000 1000000000 1000000000 1000000000\n') == '265359409'
    assert solve('1\n1000000000\n') == '889069407'
    assert solve('3\n5928 4022 1090\n') == '333013230'
    assert solve('1\n335682121\n') == '10070802'
    assert solve('2\n217986303 836060635\n') == '711203646'
    assert solve('3\n305323189 510321075 433250412\n') == '613016449'
    assert solve('4\n18 69 73 14\n') == '67056'
    assert solve('5\n957 235 130 202 764\n') == '11644490'
    assert solve('6\n8 4 7 2 3 2\n') == '1716'
    assert solve('7\n9 9 5 3 1 8 9\n') == '3388'
    assert solve('8\n70 59 99 79 93 55 15 61\n') == '434808'
    assert solve('9\n824676 969582 907196 835924 807294 691340 523083 581257 830608\n') == '892416655'
    assert solve('10\n4915446 7629450 1632197 6804641 4858420 8397903 3657129 9543999 8324770 9285052\n') == '280933096'
    print('OK')

if __name__ == '__main__':
    main()
