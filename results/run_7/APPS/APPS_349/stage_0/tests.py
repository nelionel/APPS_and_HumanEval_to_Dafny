import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 2\n2 10\n11 5\n9 4\n3 12\n') == 'Possible\n'
    assert solve('2 3\n2 4 5\n4 5 6\n3 6 7\n8 10 11\n') == 'Possible\n'
    assert solve('3 2\n1 3\n2 4\n5 10\n3 1\n3 6\n4 8\n') == 'Impossible\n'
    assert solve('1 1\n1\n1\n') == 'Possible\n'
    assert solve('1 20\n24113077 23454965 177666364 189267262 288203127 425702241 443748582 497192900 500408108 507081270 624761160 631677991 696654683 761843396 812804599 812841278 843770568 869392361 949349095 968479911\n16829544 25736255 99598087 115911995 176453954 263429812 351215090 378014815 552062882 574845969 512322624 590282812 661540376 712718129 886414197 922259985 933237957 936098789 939676223 966862085\n') == 'Possible\n'
    assert solve('20 1\n66723051\n192052119\n224590623\n285234278\n167627491\n337383819\n374082795\n457862809\n434684264\n480651568\n509016946\n512760752\n577998249\n647547233\n737914492\n753247062\n687137696\n799938346\n957366563\n986223900\n47472129\n101178650\n145468869\n145519928\n311820460\n208565256\n303503995\n326456874\n472277646\n473761370\n493557409\n497115206\n518893690\n567441986\n615260095\n679825548\n782224818\n786514557\n861357063\n909226227\n') == 'Possible\n'
    assert solve('2 2\n2 3\n4 6\n1 2\n5 4\n') == 'Impossible\n'
    assert solve('2 2\n1 3\n3 5\n1 2\n2 1\n') == 'Impossible\n'
    assert solve('2 2\n1 3\n3 4\n1 3\n3 2\n') == 'Impossible\n'
    assert solve('2 2\n3 4\n1 2\n3 4\n1 2\n') == 'Impossible\n'
    assert solve('2 2\n1 2\n5 4\n1 3\n3 4\n') == 'Impossible\n'
    assert solve('2 2\n1 2\n3 1\n9 10\n11 1\n') == 'Impossible\n'
    assert solve('2 2\n1 2\n1 2\n1 2\n1 2\n') == 'Impossible\n'
    assert solve('2 2\n9 10\n11 12\n1 2\n2 2\n') == 'Impossible\n'
    assert solve('2 2\n1 2\n1 2\n1 2\n2 3\n') == 'Impossible\n'
    assert solve('2 3\n1 3 2\n4 5 6\n7 8 9\n10 11 12\n') == 'Impossible\n'
    assert solve('1 2\n1 2\n9 9\n') == 'Impossible\n'
    assert solve('1 3\n5 6 7\n1 1 1\n') == 'Impossible\n'
    assert solve('2 3\n2 3 4\n1 2 3\n2 3 4\n1 2 3\n') == 'Impossible\n'
    assert solve('2 2\n3 4\n1 2\n5 6\n3 4\n') == 'Impossible\n'
    print('OK')

if __name__ == '__main__':
    main()
