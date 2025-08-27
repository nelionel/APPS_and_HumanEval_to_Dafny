import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\nip cc\n') == 'icpc\n'
    assert solve('8\nhmhmnknk uuuuuuuu\n') == 'humuhumunukunuku\n'
    assert solve('5\naaaaa aaaaa\n') == 'aaaaaaaaaa\n'
    assert solve('100\naernvaoeiuraxmueiwovioxmuaioervuaionuxiaomuahlhakaqduwbuvpgrrgreiufwuiaubewobsjdhfbajkslfhjcaklyuwee aibfaeqpwidbcuoifnydukfbavysknxyualdyksayfkjdafqiryekucyuwepaasfdasdfiocaudmiovuandksfucnaldsfumioxa\n') == 'aaeirbnfvaaeoqepiwuirdabxcmuuoeiifwnoyvdiuokxfmbuaaviyosekrnvxuyauiaolnduyxkisaaoymfukajhdlahfaqkiarqydeukwubcuyvupwgerpragarsefiduafswdufiiaoucbaeuwdombisojvduhafnbdakjskfsulcfnhajlcdaskfluymuiwoexea\n'
    assert solve('1\nt j\n') == 'tj\n'
    assert solve('40\nttttttttttttthttttttttttttttdttttttttttt dtttttstttttttttttttttttttttttttttgttttt\n') == 'tdtttttttttttstttttttttttthtttttttttttttttttttttttttttttdttttttttttttgtttttttttt\n'
    assert solve('26\nabcdefghijklmnopqrstuvwxyz abcdefghijklmnopqrstuvwxyz\n') == 'aabbccddeeffgghhiijjkkllmmnnooppqqrrssttuuvvwwxxyyzz\n'
    assert solve('86\naeuvioabsuidacdlanhdkagiuqbyvuifmdauioxbsafbviosaubidosavudfioauiowefuayuiefyanudynifc raugauqaeiwuofuabsdfuamdukfbukfbhufehacufkshakjhaixhqnwoiqnduiodkwuxqdowiucnqwdiqonuis\n') == 'areauuvgiaouaqbaseuiiwduaocfdulaabnshddfkuaagmiduuqkbfybvuukiffbmhduafueihoaxcbusfakfsbhvaikojshaauibxihdqonswaoviuqdnfdiuoiaoudikowwuexfqudaoywuiiuecfnyqawnduidqyonniufics\n'
    print('OK')

if __name__ == '__main__':
    main()
