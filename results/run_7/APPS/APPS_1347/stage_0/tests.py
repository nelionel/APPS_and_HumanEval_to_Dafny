import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\nAbRb r Zz\n4\nxR abRb\naA xr\nzz Z\nxr y\n') == '2 6\n'
    assert solve('2\nRuruRu fedya\n1\nruruRU fedor\n') == '1 10\n'
    assert solve('1\nffff\n1\nffff r\n') == '0 4\n'
    assert solve('2\nYURA YUrA\n1\nyura fedya\n') == '0 10\n'
    assert solve('5\nhello my name is fedya\n2\nhello hi\nis i\n') == '0 14\n'
    assert solve('5\nawiuegjsrkjshegkjshegseg g soeigjseg www s\n3\nwww s\nawiuegjsrkjshegkjshegseg wwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwww\nwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwww www\n') == '0 13\n'
    assert solve('5\naa bb cc ee ff\n5\naa a\nbb aa\ncc bb\nee cc\nff bb\n') == '0 5\n'
    assert solve('7\nraki vezde est awjgkawkgjn ttttt raki raks\n4\nraks rks\nrks raks\nraki raks\nvezde pss\n') == '3 31\n'
    assert solve('5\nfedor fedya www awwwwwww a\n5\nr a\nfedor fedr\nwww a\nawwwwwww www\na r\n') == '1 12\n'
    assert solve('1\nYURA\n1\nyura lesha\n') == '0 5\n'
    assert solve('2\nABBABAABBAABABBABAABABBAABBABAABBAABABBAABBABAABABBABAABBAABABBA ABBABAABBAABABBABAABABBAABBABAABBAABABBAABBABAABABBABAABBAABABA\n2\nABBABAABBAABABBABAABABBAABBABAABBAABABBAABBABAABABBABAABBAABABA neuzaiheshi\nABBABAABBAABABBABAABABBAABBABAABBAABABBAABBABAABABBABAABBAABABBA ABBABAABBAABABBABAABABBAABBABAABBAABABBAABBABAABABBABAABBAABABA\n') == '0 22\n'
    assert solve('10\nlalka lolka yura lesha fedya bredor tourist www qqq gruihdrkgjp\n11\nlalka lolka\nlolka lalka\nyura lolka\nlalka poka\nfedya bredor\nbredor yura\ntourist bredor\nwww qqq\nqqq w\nw g\ngruihdrkgjp bredor\n') == '0 35\n'
    assert solve('1\nR\n0\n') == '1 1\n'
    assert solve('3\nreka greka rak\n11\nrek rak\nrak grek\nreka rak\ngreka reka\nrak reka\nrak greka\ngreka rak\nlol rek\nlol rak\nLO lol\nABA BA\n') == '3 9\n'
    assert solve('3\nreka greka rak\n13\nrek rak\nrak grek\nreka rak\ngreka reka\nrak reka\nrak greka\ngreka rak\nlol rek\nlol rak\nlol LO\nABA BA\nLOLKA rak\nrak lol\n') == '0 6\n'
    assert solve('1\nr\n0\n') == '1 1\n'
    assert solve('5\nfEdOR Is A bAd BoY\n2\nboy boYy\nFeDor fedyaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\n') == '0 70\n'
    assert solve('1\nyrwlqadsfw\n2\nmnqdxczpyo a\na mnqdxczpyo\n') == '1 10\n'
    assert solve('4\nr rr rrr rrrr\n9\nrr rrr\nrrrr rr\nr rr\nr rrrr\nrrr rr\nrrr rrr\nrr rrr\nrr r\nr r\n') == '4 4\n'
    print('OK')

if __name__ == '__main__':
    main()
