import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('bbaze\n3\nbzb 2\naeb 3\nba 10\n') == '8\n'
    assert solve('abacaba\n4\naba 2\nbcc 1\ncaa 2\nbbb 5\n') == '18\n'
    assert solve('xyz\n4\naxx 8\nza 1\nefg 4\nt 1\n') == '-1\n'
    assert solve('aaabbtttefg\n6\nabbbca 3\nffatgg 2\nyioa 4\nppaeg 2\naetgffff 4\ntreiiaav 10\n') == '34\n'
    assert solve('tatarioispoe\n5\ntyfad 3\npopsia 10\ntszza 3\nioioioio 4\nrarartteea 3\n') == '33\n'
    assert solve('abcdabcd\n4\nabc 10\nab 3\nefg 3\nsahdjqwegadjhgasddddd 5\n') == '-1\n'
    assert solve('jnwjjnj\n5\njwjj 10\nw 3\njn 8\nnnjnnjw 0\nnjn 4\n') == '15\n'
    assert solve('jjrrj\n10\nrrr 1\njjr 1\nrjjj 2\nrjr 1\njjj 2\njj 0\njjr 1\nr 0\nj 3\nrj 4\n') == '13\n'
    assert solve('ttkdddjffp\n10\npjpeds 10\nsikkj 3\ni 0\nbie 4\nttbk 7\nsdbtiijb 2\nss 3\nebjt 10\np 8\nsfeppt 9\n') == '-1\n'
    assert solve('twjlurqzfgayvrtpxhim\n30\ndwrvsqel 5\nvynx 3\nztsffsqw 6\ntxbdos 8\njahla 9\nk 6\np 5\ntqkrooxqtu 0\ntnpgcoxs 10\neuvxbsm 4\nnrbhmh 9\nii 4\nqmqsndmcvg 9\nhdtj 10\nnukhd 9\nqcknuopm 3\nolzxz 8\njt 5\nvtjlfqrjmb 6\nlevduxh 6\nde 7\nbxctx 5\nsocuozifj 1\nyvvd 3\nq 1\nbrmjhasvjk 6\nj 7\ntemzqxb 3\npxpi 6\nxegdemdgzi 6\n') == '96\n'
    assert solve('vwwvwwvwvwwv\n50\nwwvww 2\nwvv 0\nwvvv 1\nvww 5\nvv 4\nw 0\nv 6\nwvvwvv 6\nwwv 1\nvvvw 0\nvvv 1\nvvvvv 3\nvv 5\nvvvvww 4\nwwvwwv 1\nwwwvvw 2\nwvwww 4\nww 5\nwvvw 4\nww 3\nvvvv 6\nwwwvv 4\nvwvw 6\nv 0\nwvvwvv 3\nvv 0\nww 2\nvv 6\nwvvw 3\nw 6\nwwvwwv 0\nvwww 5\nwwvw 3\nw 5\nvw 4\nwv 2\nwvvvwv 6\nwvwwvw 3\nwwwwww 6\nvvvwww 6\nvvv 6\nwwvw 0\nvwwvw 3\nw 4\nvv 3\nwvvwvv 6\nvvwwv 5\nvv 6\nvww 5\nv 5\n') == '58\n'
    assert solve('gjvloevyfiwysrzapfyyh\n3\nt 1\nr 0\nc 0\n') == '-1\n'
    assert solve('z\n5\ng 9\nkfpocdpy 5\nblrxt 10\ndsxgcf 6\nyiasu 1\n') == '-1\n'
    assert solve('ffbj\n10\nyzzyu 10\njaujvabz 9\nuqvbqyazcz 10\nzzbcq 3\nvzczjja 1\nbjbquzz 3\naf 8\nvj 6\nzbjbaucj 3\nqucafqq 8\n') == '21\n'
    assert solve('pmjafkxnjsmhebnmdmbm\n5\nennerpkefuisnbwiupwripixpwbjhamkumbbeifsxsbpaofbpkfzyzanybp 76\nkrzefdpni 82\noybmamibkknobxxeaodeapwozirddjrdbroskfadzsxmepdoembuapemniuhjwsp 84\nwxzxadinxubeeoumszozxnexnxhynhfsxwmojhyzjzpounfkximnohrxsapjmkjhxfaymzu 90\nozfsdprykiuusajddxzemxrxsxmrfhnjyfyyisuuorxkpmoeupfxbhufraiyahxunukmhkeuaakbhwp 35\n') == '29\n'
    assert solve('bhtqhbqttnnnhnbnqbqnbhqqhnhbqhqhthhhttnbbhbnqtqbqnntnnqthhtt\n20\nhbnh 3\nbtnn 5\nttq 0\nbhnh 2\nqntqt 1\nhnbb 0\nhq 0\nqtnbn 4\nh 0\nt 0\nbq 3\nbh 0\ntqqnn 3\nqbnh 0\nntbt 1\nnbb 1\nnqnnn 3\nqh 1\nhqn 3\nn 3\n') == '-1\n'
    assert solve('zzttfhudetfskeekfkkuffsdbpdbuttcsrjdbsfdfodopuhzcfkubospmrsoeohmbbjmsbfe\n10\ncmod 2\nub 5\nssbzfj 0\nce 1\nzdz 2\nfm 0\ndz 3\njsd 5\nssjpjtf 3\nrbur 4\n') == '-1\n'
    assert solve('wwhiwjwwihxxxjhxxxxwjxjijhjjhwhhjixxhxjjixxxjiwiwxh\n1\nijwii 86\n') == '-1\n'
    assert solve('upumummuumpmumumupppp\n10\np 3\np 1\nu 1\nu 3\nupm 1\num 1\npu 0\nm 1\nm 1\nmum 0\n') == '-1\n'
    assert solve('wvokxtxxeh\n40\nvjf 4\nxxh 4\nzdh 0\nkzk 4\nhgpeb 1\njee 3\nllg 4\nyr 4\nulmbi 4\nt 4\njjg 0\nn 1\nnf 5\nrd 0\nm 1\ntaacp 2\nt 4\nirnf 1\nq 1\nqadr 1\nggis 0\nllo 2\npng 3\nxu 2\njha 1\njyik 2\ncx 3\nhdey 0\nxhh 4\nh 4\nu 5\nv 3\nx 1\ngzy 0\nvwz 2\nm 3\ncvgst 0\npevwn 0\nxkt 3\nuuj 5\n') == '107\n'
    print('OK')

if __name__ == '__main__':
    main()
