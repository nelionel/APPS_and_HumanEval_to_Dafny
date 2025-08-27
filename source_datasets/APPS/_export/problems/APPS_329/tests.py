import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('nniinneetteeeenn\n') == '2'
    assert solve('nneteenabcnneteenabcnneteenabcnneteenabcnneteenabcii\n') == '2'
    assert solve('nineteenineteen\n') == '2'
    assert solve('nssemsnnsitjtihtthij\n') == '0'
    assert solve('eehihnttehtherjsihihnrhimihrjinjiehmtjimnrss\n') == '1'
    assert solve('rrrteiehtesisntnjirtitijnjjjthrsmhtneirjimniemmnrhirssjnhetmnmjejjnjjritjttnnrhnjs\n') == '2'
    assert solve('mmrehtretseihsrjmtsenemniehssnisijmsnntesismmtmthnsieijjjnsnhisi\n') == '2'
    assert solve('hshretttnntmmiertrrnjihnrmshnthirnnirrheinnnrjiirshthsrsijtrrtrmnjrrjnresnintnmtrhsnjrinsseimn\n') == '1'
    assert solve('snmmensntritetnmmmerhhrmhnehehtesmhthseemjhmnrti\n') == '2'
    assert solve('rmeetriiitijmrenmeiijt\n') == '0'
    assert solve('ihimeitimrmhriemsjhrtjtijtesmhemnmmrsetmjttthtjhnnmirtimne\n') == '1'
    assert solve('rhtsnmnesieernhstjnmmirthhieejsjttsiierhihhrrijhrrnejsjer\n') == '2'
    assert solve('emmtjsjhretehmiiiestmtmnmissjrstnsnjmhimjmststsitemtttjrnhsrmsenjtjim\n') == '2'
    assert solve('nmehhjrhirniitshjtrrtitsjsntjhrstjehhhrrerhemehjeermhmhjejjesnhsiirheijjrnrjmminneeehtm\n') == '3'
    assert solve('hsntijjetmehejtsitnthietssmeenjrhhetsnjrsethisjrtrhrierjtmimeenjnhnijeesjttrmn\n') == '3'
    assert solve('jnirirhmirmhisemittnnsmsttesjhmjnsjsmntisheneiinsrjsjirnrmnjmjhmistntersimrjni\n') == '1'
    assert solve('neithjhhhtmejjnmieishethmtetthrienrhjmjenrmtejerernmthmsnrthhtrimmtmshm\n') == '2'
    assert solve('sithnrsnemhijsnjitmijjhejjrinejhjinhtisttteermrjjrtsirmessejireihjnnhhemiirmhhjeet\n') == '3'
    assert solve('jrjshtjstteh\n') == '0\n'
    assert solve('jsihrimrjnnmhttmrtrenetimemjnshnimeiitmnmjishjjneisesrjemeshjsijithtn\n') == '2'
    print('OK')

if __name__ == '__main__':
    main()
