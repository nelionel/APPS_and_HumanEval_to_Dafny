import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('abcdd\n') == '3 abc\n2 bc\n1 c\n0 \n1 d\n'
    assert solve('abbcdddeaaffdfouurtytwoo\n') == '18 abbcd...tw\n17 bbcdd...tw\n16 bcddd...tw\n15 cddde...tw\n14 dddea...tw\n13 ddeaa...tw\n12 deaad...tw\n11 eaadf...tw\n10 aadfortytw\n9 adfortytw\n8 dfortytw\n9 fdfortytw\n8 dfortytw\n7 fortytw\n6 ortytw\n5 rtytw\n6 urtytw\n5 rtytw\n4 tytw\n3 ytw\n2 tw\n1 w\n0 \n1 o\n'
    assert solve('g\n') == '1 g\n'
    assert solve('tt\n') == '0 \n1 t\n'
    assert solve('go\n') == '2 go\n1 o\n'
    assert solve('eefffffffkkkkxxxx\n') == '3 eef\n2 ef\n1 f\n0 \n1 f\n0 \n1 f\n0 \n1 f\n0 \n1 k\n0 \n1 k\n0 \n1 x\n0 \n1 x\n'
    assert solve('jjjjjjjjkkdddddiirg\n') == '9 dddddiirg\n10 jdddddiirg\n9 dddddiirg\n10 jdddddiirg\n9 dddddiirg\n10 jdddddiirg\n9 dddddiirg\n10 jdddddiirg\n9 dddddiirg\n10 kdddddiirg\n9 dddddiirg\n8 ddddiirg\n7 dddiirg\n6 ddiirg\n5 diirg\n4 iirg\n3 irg\n2 rg\n1 g\n'
    assert solve('nnnnnnwwwwwwxll\n') == '13 nnnnn...wx\n12 nnnnn...wx\n11 nnnnw...wx\n10 nnnwwwwwwx\n9 nnwwwwwwx\n8 nwwwwwwx\n7 wwwwwwx\n6 wwwwwx\n5 wwwwx\n4 wwwx\n3 wwx\n2 wx\n1 x\n0 \n1 l\n'
    assert solve('kkkkkccaaaaaqqqqqqqq\n') == '2 ka\n1 a\n2 ka\n1 a\n2 ka\n1 a\n2 ca\n1 a\n0 \n1 a\n0 \n1 a\n0 \n1 q\n0 \n1 q\n0 \n1 q\n0 \n1 q\n'
    assert solve('iiiiilleeeeeejjjjjjn\n') == '14 ieeee...jn\n13 eeeee...jn\n14 ieeee...jn\n13 eeeee...jn\n14 ieeee...jn\n13 eeeee...jn\n14 leeee...jn\n13 eeeee...jn\n12 eeeee...jn\n11 eeeej...jn\n10 eeejjjjjjn\n9 eejjjjjjn\n8 ejjjjjjn\n7 jjjjjjn\n6 jjjjjn\n5 jjjjn\n4 jjjn\n3 jjn\n2 jn\n1 n\n'
    assert solve('xxxxxxxxxxxxxxtttttt\n') == '0 \n1 x\n0 \n1 x\n0 \n1 x\n0 \n1 x\n0 \n1 x\n0 \n1 x\n0 \n1 x\n0 \n1 t\n0 \n1 t\n0 \n1 t\n'
    assert solve('iiiiiitttttyyyyyyyyp\n') == '8 iiiiiitp\n7 iiiiitp\n6 iiiitp\n5 iiitp\n4 iitp\n3 itp\n2 tp\n1 p\n2 tp\n1 p\n2 tp\n1 p\n2 yp\n1 p\n2 yp\n1 p\n2 yp\n1 p\n2 yp\n1 p\n'
    assert solve('arexjrujgilmbbao\n') == '14 arexj...ao\n13 rexjr...ao\n12 exjru...ao\n11 xjruj...ao\n10 jrujgilmao\n9 rujgilmao\n8 ujgilmao\n7 jgilmao\n6 gilmao\n5 ilmao\n4 lmao\n3 mao\n2 ao\n3 bao\n2 ao\n1 o\n'
    assert solve('pcsblopqyxnngyztsn\n') == '16 pcsbl...sn\n15 csblo...sn\n14 sblop...sn\n13 blopq...sn\n12 lopqy...sn\n11 opqyx...sn\n10 pqyxgyztsn\n9 qyxgyztsn\n8 yxgyztsn\n7 xgyztsn\n6 gyztsn\n7 ngyztsn\n6 gyztsn\n5 yztsn\n4 ztsn\n3 tsn\n2 sn\n1 n\n'
    assert solve('hhgxwyrjemygfgs\n') == '13 gxwyr...gs\n14 hgxwy...gs\n13 gxwyr...gs\n12 xwyrj...gs\n11 wyrje...gs\n10 yrjemygfgs\n9 rjemygfgs\n8 jemygfgs\n7 emygfgs\n6 mygfgs\n5 ygfgs\n4 gfgs\n3 fgs\n2 gs\n1 s\n'
    assert solve('yaryoznawafbayjwkfl\n') == '19 yaryo...fl\n18 aryoz...fl\n17 ryozn...fl\n16 yozna...fl\n15 oznaw...fl\n14 znawa...fl\n13 nawaf...fl\n12 awafb...fl\n11 wafba...fl\n10 afbayjwkfl\n9 fbayjwkfl\n8 bayjwkfl\n7 ayjwkfl\n6 yjwkfl\n5 jwkfl\n4 wkfl\n3 kfl\n2 fl\n1 l\n'
    assert solve('iivvottssxllnaaaessn\n') == '14 iioss...en\n13 iossx...en\n12 ossxl...en\n13 vossx...en\n12 ossxl...en\n11 ssxll...en\n12 tssxl...en\n11 ssxll...en\n10 sxllnaaaen\n9 xllnaaaen\n8 llnaaaen\n7 lnaaaen\n6 naaaen\n5 aaaen\n4 aaen\n3 aen\n2 en\n1 n\n2 sn\n1 n\n'
    assert solve('jvzzkkhhssppkxxegfcc\n') == '8 jvhhkegf\n7 vhhkegf\n6 hhkegf\n7 zhhkegf\n6 hhkegf\n7 khhkegf\n6 hhkegf\n5 hkegf\n4 kegf\n5 skegf\n4 kegf\n5 pkegf\n4 kegf\n3 egf\n4 xegf\n3 egf\n2 gf\n1 f\n0 \n1 c\n'
    assert solve('eaaccuuznlcoaaxxmmgg\n') == '12 eaacc...co\n11 aaccu...co\n10 accuuznlco\n9 ccuuznlco\n8 cuuznlco\n7 uuznlco\n6 uznlco\n5 znlco\n4 nlco\n3 lco\n2 co\n1 o\n0 \n1 a\n0 \n1 x\n0 \n1 m\n0 \n1 g\n'
    assert solve('qqppennigzzyydookjjl\n') == '8 eigdkjjl\n9 qeigdkjjl\n8 eigdkjjl\n9 peigdkjjl\n8 eigdkjjl\n7 igdkjjl\n8 nigdkjjl\n7 igdkjjl\n6 gdkjjl\n5 dkjjl\n6 zdkjjl\n5 dkjjl\n6 ydkjjl\n5 dkjjl\n4 kjjl\n5 okjjl\n4 kjjl\n3 jjl\n2 jl\n1 l\n'
    print('OK')

if __name__ == '__main__':
    main()
