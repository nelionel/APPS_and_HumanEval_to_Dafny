import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n#book\n#bigtown\n#big\n') == '#b\n#big\n#big\n'
    assert solve('3\n#book\n#cool\n#cold\n') == '#book\n#co\n#cold\n'
    assert solve('4\n#car\n#cart\n#art\n#at\n') == '#\n#\n#art\n#at\n'
    assert solve('3\n#apple\n#apple\n#fruit\n') == '#apple\n#apple\n#fruit\n'
    assert solve('1\n#h\n') == '#h\n'
    assert solve('2\n#y\n#q\n') == '#\n#q\n'
    assert solve('3\n#sima\n#simb\n#sima\n') == '#sim\n#sim\n#sima\n'
    assert solve('1\n#lxqnqdnkpeayhxh\n') == '#lxqnqdnkpeayhxh\n'
    assert solve('6\n#abu\n#abc\n#ac\n#bk\n#bmm\n#bb\n') == '#ab\n#abc\n#ac\n#b\n#b\n#bb\n'
    assert solve('7\n#a\n#aab\n#abc\n#abq\n#ab\n#ac\n#z\n') == '#a\n#aab\n#ab\n#ab\n#ab\n#ac\n#z\n'
    assert solve('15\n#a\n#a\n#b\n#c\n#e\n#i\n#k\n#m\n#o\n#r\n#u\n#v\n#w\n#w\n#e\n') == '#\n#\n#\n#\n#\n#\n#\n#\n#\n#\n#\n#\n#\n#\n#e\n'
    assert solve('5\n#abcde\n#abcd\n#abc\n#ab\n#a\n') == '#a\n#a\n#a\n#a\n#a\n'
    assert solve('5\n#xyz\n#yzx\n#zzxy\n#zzy\n#yz\n') == '#\n#\n#\n#\n#yz\n'
    assert solve('15\n#a\n#b\n#c\n#c\n#f\n#h\n#i\n#j\n#l\n#l\n#q\n#q\n#u\n#z\n#z\n') == '#a\n#b\n#c\n#c\n#f\n#h\n#i\n#j\n#l\n#l\n#q\n#q\n#u\n#z\n#z\n'
    assert solve('6\n#jgpajxhyrlbnpcfkklkfjflexcbhza\n#jgpajxhyrlbnpcfkklkfjflexcbhz\n#jgpajxhyrlbnpcfkklkfjflexcb\n#jgpajxhyrlbnpcfkklkfjflex\n#jgpajxhyrlbnpcfkklkfjf\n#jgpajxhyrlbnpcfkk\n') == '#jgpajxhyrlbnpcfkk\n#jgpajxhyrlbnpcfkk\n#jgpajxhyrlbnpcfkk\n#jgpajxhyrlbnpcfkk\n#jgpajxhyrlbnpcfkk\n#jgpajxhyrlbnpcfkk\n'
    assert solve('37\n#dut\n#du\n#du\n#dxzd\n#dxz\n#dxz\n#dyyr\n#dyy\n#dyy\n#dzuo\n#dzu\n#dzu\n#wldl\n#wld\n#wl\n#wl\n#xeuu\n#xeu\n#xe\n#xe\n#ytki\n#ytk\n#yt\n#yt\n#yvbn\n#yvb\n#yvb\n#zvip\n#zvi\n#zv\n#zv\n#zzag\n#zza\n#zza\n#zznz\n#zznz\n#zzo\n') == '#du\n#du\n#du\n#dxz\n#dxz\n#dxz\n#dyy\n#dyy\n#dyy\n#dzu\n#dzu\n#dzu\n#wl\n#wl\n#wl\n#wl\n#xe\n#xe\n#xe\n#xe\n#yt\n#yt\n#yt\n#yt\n#yvb\n#yvb\n#yvb\n#zv\n#zv\n#zv\n#zv\n#zza\n#zza\n#zza\n#zznz\n#zznz\n#zzo\n'
    assert solve('2\n#aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaab\n#aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\n') == '#aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\n#aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\n'
    print('OK')

if __name__ == '__main__':
    main()
