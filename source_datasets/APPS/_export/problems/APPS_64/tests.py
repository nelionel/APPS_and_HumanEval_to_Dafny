import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 2\naabb\n') == 'YES\n'
    assert solve('6 3\naacaab\n') == 'NO\n'
    assert solve('2 2\nlu\n') == 'YES\n'
    assert solve('5 3\novvoo\n') == 'YES\n'
    assert solve('36 13\nbzbzcffczzcbcbzzfzbbfzfzzbfbbcbfccbf\n') == 'YES\n'
    assert solve('81 3\nooycgmvvrophvcvpoupepqllqttwcocuilvyxbyumdmmfapvpnxhjhxfuagpnntonibicaqjvwfhwxhbv\n') == 'NO\n'
    assert solve('100 100\nxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx\n') == 'YES\n'
    assert solve('100 1\nnubcvvjvbjgnjsdkajimdcxvewbcytvfkihunycdrlconddlwgzjasjlsrttlrzsumzpyumpveglfqzmaofbshbojmwuwoxxvrod\n') == 'NO\n'
    assert solve('100 13\nvyldolgryldqrvoldvzvrdrgorlorszddtgqvrlisxxrxdxlqtvtgsrqlzixoyrozxzogqxlsgzdddzqrgitxxritoolzolgrtvl\n') == 'YES\n'
    assert solve('18 6\njzwtnkvmscqhmdlsxy\n') == 'YES\n'
    assert solve('21 2\nfscegcqgzesefghhwcexs\n') == 'NO\n'
    assert solve('32 22\ncduamsptaklqtxlyoutlzepxgyfkvngc\n') == 'YES\n'
    assert solve('49 27\noxyorfnkzwsfllnyvdhdanppuzrnbxehugvmlkgeymqjlmfxd\n') == 'YES\n'
    assert solve('50 24\nxxutzjwbggcwvxztttkmzovtmuwttzcbwoztttohzzxghuuthv\n') == 'YES\n'
    assert solve('57 35\nglxshztrqqfyxthqamagvtmrdparhelnzrqvcwqxjytkbuitovkdxueul\n') == 'YES\n'
    assert solve('75 23\nittttiiuitutuiiuuututiuttiuiuutuuuiuiuuuuttuuttuutuiiuiuiiuiitttuututuiuuii\n') == 'NO\n'
    assert solve('81 66\nfeqevfqfebhvubhuuvfuqheuqhbeeuebehuvhffvbqvqvfbqqvvhevqffbqqhvvqhfeehuhqeqhueuqqq\n') == 'YES\n'
    assert solve('93 42\npqeiafraiavfcteumflpcbpozcomlvpovlzdbldvoopnhdoeqaopzthiuzbzmeieiatthdeqovaqfipqlddllmfcrrnhb\n') == 'YES\n'
    assert solve('100 53\nizszyqyndzwzyzgsdagdwdazadiawizinagqqgczaqqnawgijziziawzszdjdcqjdjqiwgadydcnqisaayjiqqsscwwzjzaycwwc\n') == 'YES\n'
    assert solve('100 14\nvkrdcqbvkwuckpmnbydmczdxoagdsgtqxvhaxntdcxhjcrjyvukhugoglbmyoaqexgtcfdgemmizoniwtmisqqwcwfusmygollab\n') == 'YES\n'
    print('OK')

if __name__ == '__main__':
    main()
