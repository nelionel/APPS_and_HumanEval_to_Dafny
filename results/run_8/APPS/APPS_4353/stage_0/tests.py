import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('happy,newyear,enjoy\n') == 'happy newyear enjoy\n'
    assert solve('haiku,atcoder,tasks\n') == 'haiku atcoder tasks\n'
    assert solve('abcde,fghihgf,edcba\n') == 'abcde fghihgf edcba\n'
    assert solve('mzbmw,yydiadt,coueg\n') == 'mzbmw yydiadt coueg\n'
    assert solve('dbyfw,rpwbpuv,ifnua\n') == 'dbyfw rpwbpuv ifnua\n'
    assert solve('wyndm,tqvkgkb,tytsz\n') == 'wyndm tqvkgkb tytsz\n'
    assert solve('twfle,sjzzszf,tzfpn\n') == 'twfle sjzzszf tzfpn\n'
    assert solve('cguem,rczqxyc,vdqnk\n') == 'cguem rczqxyc vdqnk\n'
    assert solve('pnxnn,muduhzn,aquud\n') == 'pnxnn muduhzn aquud\n'
    assert solve('avrnc,fwujpcm,ggjmc\n') == 'avrnc fwujpcm ggjmc\n'
    print('OK')

if __name__ == '__main__':
    main()
