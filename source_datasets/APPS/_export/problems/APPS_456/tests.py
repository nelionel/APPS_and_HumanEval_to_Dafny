import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7\naogogob\n') == 'a***b\n'
    assert solve('13\nogogmgogogogo\n') == '***gmg***\n'
    assert solve('9\nogoogoogo\n') == '*********\n'
    assert solve('32\nabcdefogoghijklmnogoopqrstuvwxyz\n') == 'abcdef***ghijklmn***opqrstuvwxyz\n'
    assert solve('100\nggogogoooggogooggoggogggggogoogoggooooggooggoooggogoooggoggoogggoogoggogggoooggoggoggogggogoogggoooo\n') == 'gg***oogg***oggoggoggggg******ggooooggooggooogg***ooggoggoogggo***ggogggoooggoggoggoggg***ogggoooo\n'
    assert solve('10\nogooggoggo\n') == '***oggoggo\n'
    assert solve('20\nooggooogooogooogooog\n') == 'ooggoo***o***o***oog\n'
    assert solve('30\ngoggogoooggooggggoggoggoogoggo\n') == 'gogg***ooggooggggoggoggo***ggo\n'
    assert solve('40\nogggogooggoogoogggogooogogggoogggooggooo\n') == 'oggg***oggo***oggg***o***gggoogggooggooo\n'
    assert solve('50\noggggogoogggggggoogogggoooggooogoggogooogogggogooo\n') == 'ogggg***ogggggggo***gggoooggoo***gg***o***ggg***oo\n'
    assert solve('60\nggoooogoggogooogogooggoogggggogogogggggogggogooogogogggogooo\n') == 'ggooo***gg***o***oggooggggg***gggggoggg***o***ggg***oo\n'
    assert solve('70\ngogoooggggoggoggggggoggggoogooogogggggooogggogoogoogoggogggoggogoooooo\n') == 'g***ooggggoggoggggggoggggo***o***gggggoooggg*********ggogggogg***ooooo\n'
    assert solve('80\nooogoggoooggogogoggooooogoogogooogoggggogggggogoogggooogooooooggoggoggoggogoooog\n') == 'oo***ggooogg***ggoooo******o***ggggoggggg***ogggoo***oooooggoggoggogg***ooog\n'
    assert solve('90\nooogoggggooogoggggoooogggggooggoggoggooooooogggoggogggooggggoooooogoooogooggoooogggggooooo\n') == 'oo***ggggoo***ggggoooogggggooggoggoggooooooogggoggogggooggggooooo***oo***oggoooogggggooooo\n'
    assert solve('100\ngooogoggooggggoggoggooooggogoogggoogogggoogogoggogogogoggogggggogggggoogggooogogoggoooggogoooooogogg\n') == 'goo***ggooggggoggoggoooogg***ogggo***gggo***gg***ggogggggogggggoogggoo***ggooogg***oooo***gg\n'
    assert solve('100\ngoogoogggogoooooggoogooogoogoogogoooooogooogooggggoogoggogooogogogoogogooooggoggogoooogooooooggogogo\n') == 'go***oggg***ooooggo***o*********oooo***o***oggggo***gg***o******oooggogg***oo***ooooogg***\n'
    assert solve('100\ngoogoggggogggoooggoogoogogooggoggooggggggogogggogogggoogogggoogoggoggogooogogoooogooggggogggogggoooo\n') == 'go***ggggogggoooggo******oggoggoogggggg***ggg***gggo***gggo***ggogg***o***oo***oggggogggogggoooo\n'
    assert solve('100\nogogogogogoggogogogogogogoggogogogoogoggoggooggoggogoogoooogogoogggogogogogogoggogogogogogogogogogoe\n') == '***gg***gg******ggoggooggogg******oo***oggg***gg***e\n'
    assert solve('5\nogoga\n') == '***ga\n'
    assert solve('1\no\n') == 'o\n'
    print('OK')

if __name__ == '__main__':
    main()
