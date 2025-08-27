import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n01 0\n2 1\n2extra 0\n3 1\n99 0\n') == '4\nmove 3 1\nmove 01 5\nmove 2extra 4\nmove 99 3\n'
    assert solve('2\n1 0\n2 1\n') == '3\nmove 1 07x45l\nmove 2 1\nmove 07x45l 2\n'
    assert solve('5\n1 0\n11 1\n111 0\n1111 1\n11111 0\n') == '5\nmove 1 5\nmove 11 1\nmove 1111 2\nmove 111 4\nmove 11111 3\n'
    assert solve('4\nir7oz8 1\nvj4v5t 1\nkwkahb 1\nj5s8o1 0\n') == '4\nmove ir7oz8 1\nmove vj4v5t 2\nmove kwkahb 3\nmove j5s8o1 4\n'
    assert solve('4\n3 1\n1o0bp2 0\n9tn379 0\nv04v6j 1\n') == '4\nmove 3 1\nmove v04v6j 2\nmove 1o0bp2 4\nmove 9tn379 3\n'
    assert solve('4\n1 0\nsc7czx 0\nfr4033 1\n3 0\n') == '3\nmove 1 4\nmove fr4033 1\nmove sc7czx 2\n'
    assert solve('4\n4 0\n1 0\n2 0\nizfotg 1\n') == '2\nmove 1 3\nmove izfotg 1\n'
    assert solve('4\n2 0\n3 0\n1 1\n4 1\n') == '3\nmove 2 3b4gxa\nmove 4 2\nmove 3b4gxa 4\n'
    assert solve('5\npuusew 1\npvoy4h 0\nwdzx4r 0\n1z84cx 0\nozsuvd 0\n') == '5\nmove puusew 1\nmove pvoy4h 5\nmove wdzx4r 4\nmove 1z84cx 3\nmove ozsuvd 2\n'
    assert solve('5\n949pnr 1\n9sxhcr 0\n5 1\nx8srx3 1\ncl7ppd 1\n') == '5\nmove 5 1\nmove 949pnr 2\nmove x8srx3 3\nmove cl7ppd 4\nmove 9sxhcr 5\n'
    assert solve('5\n2 0\n1 0\np2gcxf 1\nwfyoiq 1\nzjw3vg 1\n') == '5\nmove 2 5\nmove 1 4\nmove p2gcxf 1\nmove wfyoiq 2\nmove zjw3vg 3\n'
    assert solve('5\nogvgi7 0\n3 1\n4 1\n1 1\nm5nhux 0\n') == '3\nmove 4 2\nmove ogvgi7 5\nmove m5nhux 4\n'
    assert solve('5\nt6kdte 1\n2 1\n4 1\n5 1\n3 1\n') == '1\nmove t6kdte 1\n'
    assert solve('5\n2 0\n3 1\n4 0\n1 1\n5 1\n') == '3\nmove 2 8z9k33\nmove 5 2\nmove 8z9k33 5\n'
    assert solve('1\nsd84r7 1\n') == '1\nmove sd84r7 1\n'
    assert solve('1\n1 0\n') == '0\n'
    assert solve('2\n5xzjm4 0\njoa6mr 1\n') == '2\nmove joa6mr 1\nmove 5xzjm4 2\n'
    assert solve('2\n1 0\nxdkh5a 1\n') == '2\nmove 1 2\nmove xdkh5a 1\n'
    assert solve('2\n1 0\n2 0\n') == '0\n'
    assert solve('3\nz1nwrd 1\nt0xrja 0\n106qy1 0\n') == '3\nmove z1nwrd 1\nmove t0xrja 3\nmove 106qy1 2\n'
    print('OK')

if __name__ == '__main__':
    main()
