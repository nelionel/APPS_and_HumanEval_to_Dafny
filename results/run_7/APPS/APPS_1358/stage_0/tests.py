import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7 3\nabb 2\naaa -3\nbba -1\nzyz -4\nabb 5\naaa 7\nxyx 4\n') == '12\n'
    assert solve('3 1\na 1\na 2\na 3\n') == '6\n'
    assert solve('2 5\nabcde 10000\nabcde 10000\n') == '0\n'
    assert solve('10 10\nnjxbzflaka -1\nfelbvvtkja 6\ngxiuztqkcw 5\naomvscmtti 6\njsqmkoyuca -2\nwckqtzuixg 5\najktvvblef -5\nittmcsvmoa -1\nakalfzbxjn 10\nacuyokmqsj 8\n') == '31\n'
    assert solve('10 20\njvyxocgomfmrtllgmagp 13\ngvtjnyaofrswcnnifzfq 17\nqisxpseggpjfoijmqnel -5\nlenqmjiofjpggespxsiq 14\nqfzfinncwsrfoaynjtvg 14\ncaayidazlylxyisihdhx 14\npgamglltrmfmogcoxyvj 11\nxhdhisiyxlylzadiyaac 2\ntbirihfpjgbbtclpxwhv 19\nvhwxplctbbgjpfhiribt 10\n') == '109\n'
    assert solve('1 1\ne -1\n') == '0\n'
    assert solve('2 1\nt 1\nt 2\n') == '3\n'
    assert solve('1 2\nyy 1\n') == '1\n'
    assert solve('2 2\nsn 1\nns 2\n') == '3\n'
    assert solve('3 3\nada -1\nxuv -1\nvux 3\n') == '2\n'
    assert solve('4 3\ndbd 24\naba 90\ncbc 54\naba 46\n') == '190\n'
    assert solve('2 3\naaa 5\naaa -2\n') == '5\n'
    assert solve('4 3\naba 4\naba 3\naba 3\naba -2\n') == '10\n'
    assert solve('4 3\naba 4\naba 2\naba 2\naba -1\n') == '8\n'
    assert solve('3 2\naa 5\naa -2\nbb 1\n') == '5\n'
    assert solve('2 2\naa 500\naa -50\n') == '500\n'
    assert solve('2 1\na 5\na -1\n') == '5\n'
    assert solve('2 3\naba 10\naba -3\n') == '10\n'
    assert solve('2 3\naba 10\naba -9\n') == '10\n'
    print('OK')

if __name__ == '__main__':
    main()
