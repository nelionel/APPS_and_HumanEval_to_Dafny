import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 4\nxxxx\nxfax\nxcex\nxxxx\n') == '1\n'
    assert solve('4 2\nxx\ncf\nae\nxx\n') == '1\n'
    assert solve('2 3\nfac\ncef\n') == '2\n'
    assert solve('1 4\nface\n') == '0\n'
    assert solve('5 5\nwmmwn\nlurcm\nkeetd\nfokon\ncxxgx\n') == '0\n'
    assert solve('5 5\nkjxbw\neacra\nxefhx\nucmcz\npgtjk\n') == '1\n'
    assert solve('1 1\np\n') == '0\n'
    assert solve('2 5\nacdmw\nefazb\n') == '1\n'
    assert solve('5 2\ndz\nda\nsx\nyu\nzz\n') == '0\n'
    assert solve('5 5\nxeljd\nwriac\nveief\nlcacf\nbqefn\n') == '2\n'
    assert solve('5 5\nacnbx\nefacp\nlrefa\norqce\nzvbay\n') == '3\n'
    assert solve('5 5\nbyjvu\nkmaca\nalefe\nwcacg\nrefez\n') == '5\n'
    assert solve('5 5\npuxac\nbbaef\naccfa\nefaec\nligsr\n') == '5\n'
    assert solve('37 4\nacjo\nefac\nacef\nefac\nwpef\nicac\naefe\ncfac\naece\ncfaf\nyqce\nmiaf\nirce\nycaf\naefc\ncfae\nrsnc\nbacz\nqefb\npdhs\nffac\nfaef\nacfd\nacmi\nefvm\nacaz\nefpn\nacao\nefer\nacap\nefec\nacaf\nefef\nacbj\nefac\nacef\nefoz\n') == '49\n'
    assert solve('7 3\njac\naef\ncfa\naec\ncfq\ndig\nxyq\n') == '5\n'
    assert solve('35 1\ny\na\nk\ng\ni\nd\nv\nn\nl\nx\nu\nx\nu\no\nd\nf\nk\nj\nr\nm\nq\ns\nc\nd\nc\nm\nv\nh\nn\ne\nl\nt\nz\ny\no\n') == '0\n'
    assert solve('9 46\nuuexbaacesjclggslacermcbkxlcxhdgqtacdwfryxzuxc\naclrsaefakndbnzlkefenuphgcgoedhkaxefjtnkgfeaca\nefuqunpmfxdyyffyhvracozzrxlpekhtsrfhlilfmyhefg\numyacfzffvicqtdpiulefnwcojuwtfbvlxkfsiapdnzpqo\nactefvuxqptremlqjhdbdwacjxdxitxjktecvefacamjcz\neflarseklqrkayhosverpfefzirqigzlxezabhzeferkwm\nztpypwxyohtacsnnvoigqwcachtaceyxlkhfhgwbnfmklb\nfzpqeymhljiefctvqtbgcdjefkxefarbciyosmktmoziac\nbssxizyrzyhacszttwhrzspbfkgfcejybdjcpuczhrkqef\n') == '20\n'
    assert solve('7 30\nmjfracgaacacctacrreyrlkacuacay\nrlacefacefeftaeftkacacaefcefev\nacefacefacraccfaeaefefecaeacaf\nefacefacefaefaecfcfacacaecfefa\nncefacefacecacfaeaecefefcaeace\nfafaceacuafaefadcfcafacaefcfea\nzsvefafukcecfarkaeaecefecailgu\n') == '95\n'
    assert solve('2 2\nff\nee\n') == '0\n'
    assert solve('2 2\nfa\ncc\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
