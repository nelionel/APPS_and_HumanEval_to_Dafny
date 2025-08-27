import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('redcoder\n') == '1\n'
    assert solve('vvvvvv\n') == '0\n'
    assert solve('abcdabc\n') == '2\n'
    assert solve('cgayikejwockvntzlvpsfjtzlqfhoqoiahcodvinogbpuxhvohhcvhzmidloliztdhrntxqurzqjztjmwpylaknjncowkeuikhgc\n') == '30\n'
    assert solve('pgfqwbxjygkpqanpkicpaxfgeembvdgtllvtiyamxfpwtknorxxvonpntkwcffyjtvwlqgvvbzmmgfgkwezkemmxpagyihbkqidk\n') == '32\n'
    assert solve('ytmltbhwcqlwaliqyxgowpinxvugmgpzzahkhlgzajylknxzddtedijklttcaqyachjzxfgfkpdrubswvgvyeilvzincwvbolfty\n') == '34\n'
    assert solve('gkuaxmfgdvpfqnuwepptbbkbmnjbhteicmdkmcknapobfynpcpvppgsbrzpanmcmkticieocljcmroiblhycnurhfpadgcqxdqaa\n') == '31\n'
    assert solve('gemvsulkcvpykdojmctyssgyfflnbumzcroknuzvtoormedqxkxqdemnxttvzeyhlrvthuvhpfvyzspyucmyoqlypecbpiwvseg\n') == '26\n'
    assert solve('xzamzvhfwhndreischtcucykbfjqasqlbkoxjpglbppptrvfccnfvlzppgdlmmseoidlqschqwnkfvqptsriiorvfqdjhrumjfc\n') == '34\n'
    assert solve('uqoppvgpiqmsiwhpyfqnilmqkokdzowhrkzlavboipnljjlljpjwqalvxfvwpuairhxqiioqflgcwxvjupvghpadng\n') == '34\n'
    assert solve('hjvqwycocvwqvth\n') == '2\n'
    assert solve('aybmyzzankubfabovxfkoazziskrl\n') == '10\n'
    assert solve('csygtisk\n') == '3\n'
    assert solve('f\n') == '0\n'
    assert solve('zz\n') == '0\n'
    assert solve('ax\n') == '1\n'
    assert solve('za\n') == '1\n'
    assert solve('ddr\n') == '1\n'
    assert solve('ntt\n') == '1\n'
    assert solve('lol\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
