import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('abacaba\n') == 'YES\n'
    assert solve('jinotega\n') == 'NO\n'
    assert solve('aaaaaaaaaaa\n') == 'YES\n'
    assert solve('aba\n') == 'YES\n'
    assert solve('bab\n') == 'NO\n'
    assert solve('a\n') == 'YES\n'
    assert solve('abcdefghijklmnopqrstuvwxyz\n') == 'YES\n'
    assert solve('fihyxmbnzq\n') == 'NO\n'
    assert solve('aamlaswqzotaanasdhcvjoaiwdhctezzawagkdgfffeqkyrvbcrfqgkdsvximsnvmkmjyofswmtjdoxgwamsaatngenqvsvrvwlbzuoeaolfcnmdacrmdleafbsmerwmxzyylfhemnkoayuhtpbikm\n') == 'NO\n'
    assert solve('aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\n') == 'YES\n'
    assert solve('darbbbcwynbbbbaacbkvbakavabbbabzajlbajryaabbbccxraakgniagbtsswcfbkubdmcasccepybkaefcfsbzdddxgcjadybcfjtmqbspflqrdghgfwnccfveogdmifkociqscahdejctacwzbkhihajfilrgcjiofwfklifobozikcmvcfeqlidrgsgdfxffaaebzjxngsjxiclyolhjokqpdbfffooticxsezpgqkhhzmbmqgskkqvefzyijrwhpftcmbedmaflapmeljaudllojfpgfkpvgylaglrhrslxlprbhgknrctilngqccbddvpamhifsbmyowohczizjcbleehfrecjbqtxertnpfmalejmbxkhkkbyopuwlhkxuqellsybgcndvniyyxfoufalstdsdfjoxlnmigkqwmgojsppaannfstxytelluvvkdcezlqfsperwyjsdsmkvgjdbksswamhmoukcawiigkggztr\n') == 'NO\n'
    assert solve('bbbbbb\n') == 'NO\n'
    assert solve('aabbbd\n') == 'NO\n'
    assert solve('abdefghijklmnopqrstuvwxyz\n') == 'NO\n'
    assert solve('abcdeghijklmnopqrstuvwxyz\n') == 'NO\n'
    assert solve('abcdefghijklmnopqrsuvwxyz\n') == 'NO\n'
    assert solve('abcdefghijklmnopqrstuvwxy\n') == 'YES\n'
    assert solve('abcdefghijklmnopqrsutvwxyz\n') == 'NO\n'
    assert solve('acdef\n') == 'NO\n'
    assert solve('z\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
