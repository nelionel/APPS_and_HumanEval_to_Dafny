import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('hellno\n') == 'hell no \n'
    assert solve('abacaba\n') == 'abacaba \n'
    assert solve('asdfasdf\n') == 'asd fasd f \n'
    assert solve('ooo\n') == 'ooo \n'
    assert solve('moyaoborona\n') == 'moyaoborona \n'
    assert solve('jxegxxx\n') == 'jxegx xx \n'
    assert solve('orfyaenanabckumulsboloyhljhacdgcmnooxvxrtuhcslxgslfpnfnyejbxqisxjyoyvcvuddboxkqgbogkfz\n') == 'orf yaenanabc kumuls boloyh lj hacd gc mnooxv xr tuhc sl xg sl fp nf nyejb xqisx jyoyv cvudd boxk qg bogk fz \n'
    assert solve('zxdgmhsjotvajkwshjpvzcuwehpeyfhakhtlvuoftkgdmvpafmxcliqvrztloocziqdkexhzcbdgxaoyvte\n') == 'zx dg mh sjotvajk ws hj pv zcuwehpeyf hakh tl vuoft kg dm vpafm xc liqv rz tloocziqd kexh zc bd gxaoyv te \n'
    assert solve('niblehmwtycadhbfuginpyafszjbucaszihijndzjtuyuaxkrovotshtsajmdcflnfdmahzbvpymiczqqleedpofcnvhieknlz\n') == 'niblehm wt ycadh bfuginp yafs zj bucaszihijn dz jtuyuaxk rovots ht sajm dc fl nf dmahz bv py micz qq leedpofc nv hiekn lz \n'
    assert solve('pqvtgtctpkgjgxnposjqedofficoyznxlerxyqypyzpoehejtjvyafjxjppywwgeakf\n') == 'pq vt gt ct pk gj gx nposj qedofficoyz nx lerx yq yp yz poehejt jv yafj xj pp yw wgeakf \n'
    assert solve('mvjajoyeg\n') == 'mv jajoyeg \n'
    assert solve('dipxocwjosvdaillxolmthjhzhsxskzqslebpixpuhpgeesrkedhohisdsjsrkiktbjzlhectrfcathvewzficirqbdvzq\n') == 'dipxocw josv daill xolm th jh zh sx sk zq slebpixpuhp geesr kedhohisd sj sr kikt bj zl hect rf cath vewz ficirq bd vz q \n'
    assert solve('ibbtvelwjirxqermucqrgmoauonisgmarjxxybllktccdykvef\n') == 'ibb tvelw jirx qermucq rg moauonisg marj xx yb ll kt cc dy kvef \n'
    assert solve('jxevkmrwlomaaahaubvjzqtyfqhqbhpqhomxqpiuersltohinvfyeykmlooujymldjqhgqjkvqknlyj\n') == 'jxevk mr wlomaaahaubv jz qt yf qh qb hp qhomx qpiuers ltohinv fyeyk mlooujy ml dj qh gq jk vq kn ly j \n'
    assert solve('hzxkuwqxonsulnndlhygvmallghjerwp\n') == 'hz xkuwq xonsuln nd lh yg vmall gh jerw p \n'
    assert solve('jbvcsjdyzlzmxwcvmixunfzxidzvwzaqqdhguvelwbdosbd\n') == 'jb vc sj dy zl zm xw cv mixunf zxidz vw zaqq dh guvelw bdosb d \n'
    assert solve('uyrsxaqmtibbxpfabprvnvbinjoxubupvfyjlqnfrfdeptipketwghr\n') == 'uyr sxaqm tibb xp fabp rv nv binjoxubupv fy jl qn fr fdeptipketw gh r \n'
    assert solve('xfcftysljytybkkzkpqdzralahgvbkxdtheqrhfxpecdjqofnyiahggnkiuusalu\n') == 'xf cf ty sl jy ty bk kz kp qd zralahg vb kx dt heqr hf xpecd jqofn yiahg gn kiuusalu \n'
    assert solve('a\n') == 'a \n'
    assert solve('b\n') == 'b \n'
    print('OK')

if __name__ == '__main__':
    main()
