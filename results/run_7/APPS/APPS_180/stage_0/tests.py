import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('hw?ap*yn?eww*ye*ar\n12\n') == 'hwapppyewyar'
    assert solve('ab?a\n2\n') == 'aa'
    assert solve('ab?a\n3\n') == 'aba'
    assert solve('ababb\n5\n') == 'ababb'
    assert solve('ab?a\n1\n') == 'Impossible'
    assert solve('z\n1\n') == 'z'
    assert solve('n\n96\n') == 'Impossible'
    assert solve('c*b*dosavq*gwy*e*j?jx?t?li*m?fik*m*l?i?b?z?kv*wm*u*j?h?o?hg*c*hf?l*n*dl*q*t?bi*m?g*c*k?p*e*di*o?iqfn*sj?k*t?zyqz*ihjpt?a?vr?a*r\n83\n') == 'ccccccccccccccccccccccccccccccccccccccccccccccccccccdosavgwjlfikwhhdbdiqfszyqihjpvr'
    assert solve('a?u?kb*exg?l*z?xc?gbpbms*vc?ll*u*qy*g*k?k*ky?n?r?qur?m*kyr*gd?o*t*hw*hzk*u*vq*j*v*ag*ljyiu?uy*qqub?y?hbp*zsr*u*m*a?hx*ca*vvn?c\n55\n') == 'aukbbbbbbbbbbbbbexxgbpbmvlqkqukyghhzvaljyiuqquhbzshcvvc'
    assert solve('jkhu?wd?fxtgkrqmqukirdwywr?yk?hmdz?xghwgkr?pkbvsx?xe?l?\n57\n') == 'Impossible'
    assert solve('gfkesp?jh?enf?rnu?riyu?mcvtswlzerx?mumzrqh?aqbbdujqwdwezqrsn?hqxpxsq?rh?cqgzxlchgtoyevlrojxovstvo?bw\n79\n') == 'gfkespjenrnriymcvtswlzermumzrqaqbbdujqwdwezqrshqxpxsrcqgzxlchgtoyevlrojxovstvbw'
    assert solve('s?g?h?e?m?h?i?t?m?e?y?z?r?a?c?r?p?v?f?o?r?z?q?t?s?c?o?z?h?z\n34\n') == 'Impossible'
    assert solve('uduzhzchjkaddukfwqngffblohjmqbgyfrzomuznircygatbxoyfxflurhoewioptyqlpoozlksyxrntwsqozghcamszlgeawisninpntpwpuemybjwmhwmpqkurkrnjzfoppmoopwrmpylvhtntghxkavveeyfmdqsvuqiflyemklnshfrtskmyhkbzhwmlaqcasjbw\n200\n') == 'uduzhzchjkaddukfwqngffblohjmqbgyfrzomuznircygatbxoyfxflurhoewioptyqlpoozlksyxrntwsqozghcamszlgeawisninpntpwpuemybjwmhwmpqkurkrnjzfoppmoopwrmpylvhtntghxkavveeyfmdqsvuqiflyemklnshfrtskmyhkbzhwmlaqcasjbw'
    assert solve('gpejouiegzleonpiwdchbwdkjdrqsxvydqjqilapciriackdiamzxvxizagjouqhoagefmildgxxxafuxuingzaosxjzmuwlfpfccjllogrwlfxpacgdgxmqgzguqqmwynmutfpnuigclbsphhimpvsckcnxrvenhvtgegkxemybpluactvv\n91\n') == 'Impossible'
    assert solve('wd?t?a?fk?pnuuetr?emvsfrppk?o?emnskin?pn?qyv?d?rs?hvmqtwew?sy?efn?badndz?p?xixeeiofsfqewp?t?f?sgdlcw\n63\n') == 'wdtafpnuuetemvsfrppemnskipqyrhvmqtwesefbadndxixeeiofsfqewsgdlcw'
    assert solve('c?dhff?f?y?m?h?i?fj?v?rz?v?bh?m?m?t?x?g?yn?e?a?q?fb?t?k?xvsk?v?i?a?zcrz?f?i?c?ge?jo?g?j?l?suj?u?c?h?\n15\n') == 'Impossible'
    assert solve('m?tsw\n98\n') == 'Impossible'
    assert solve('z*mt*o?mxh?g\n11\n') == 'zzzzzzzmmxg'
    assert solve('npra?bhx?rr*w?f*t\n14\n') == 'nprabhxrrrrrrt'
    assert solve('d*b*w?j?n*kc?e?rdp*ca?u*gg?\n29\n') == 'ddddddddddddddddddddddddkrdcg'
    print('OK')

if __name__ == '__main__':
    main()
