import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('aba\n') == 'First\n'
    assert solve('abca\n') == 'Second\n'
    assert solve('aabb\n') == 'First\n'
    assert solve('ctjxzuimsxnarlciuynqeoqmmbqtagszuo\n') == 'Second\n'
    assert solve('gevqgtaorjixsxnbcoybr\n') == 'First\n'
    assert solve('xvhtcbtouuddhylxhplgjxwlo\n') == 'First\n'
    assert solve('desktciwoidfuswycratvovutcgjrcyzmilsmadzaegseetexygedzxdmorxzxgiqhcuppshcsjcozkopebegfmxzxxagzwoymlghgjexcgfojychyt\n') == 'First\n'
    assert solve('aaaaaaaaaaaaaaaaaaaabbbbbbbbbbbbbbbbbbbbccccccccccccccccccccddddddddddeeeeeeeeeeffffgggghhhhiiiijjjjqqqqwwwweeeerrrrttttyyyyuuuuiiiiooooppppaaaassssddddffffgggghhhhjjjjkkkkllllzzzzxxxxccccvvvvbbbbnnnnmmmm\n') == 'First\n'
    assert solve('vnvtvnxjrtffdhrfvczzoyeokjabxcilmmsrhwuakghvuabcmfpmblyroodmhfivmhqoiqhapoglwaluewhqkunzitmvijaictjdncivccedfpaezcnpwemlohbhjjlqsonuclaumgbzjamsrhuzqdqtitygggsnruuccdtxkgbdd\n') == 'First\n'
    assert solve('hxueikegwnrctlciwguepdsgupguykrntbszeqzzbpdlouwnmqgzcxejidstxyxhdlnttnibxstduwiflouzfswfikdudkazoefawm\n') == 'Second\n'
    assert solve('a\n') == 'First\n'
    assert solve('ab\n') == 'Second\n'
    assert solve('abacaba\n') == 'First\n'
    assert solve('abazaba\n') == 'First\n'
    assert solve('zz\n') == 'First\n'
    assert solve('aassddxyz\n') == 'First\n'
    assert solve('abcdefghijklmnopqrstuvwxyz\n') == 'Second\n'
    assert solve('aabc\n') == 'Second\n'
    assert solve('abcabc\n') == 'First\n'
    assert solve('aaabbbccdd\n') == 'Second\n'
    print('OK')

if __name__ == '__main__':
    main()
