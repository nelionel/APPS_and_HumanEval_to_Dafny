import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('harry potter\n') == 'hap\n'
    assert solve('tom riddle\n') == 'tomr\n'
    assert solve('a qdpinbmcrf\n') == 'aq\n'
    assert solve('wixjzniiub ssdfodfgap\n') == 'wis\n'
    assert solve('z z\n') == 'zz\n'
    assert solve('ertuyivhfg v\n') == 'ertuv\n'
    assert solve('asdfghjkli ware\n') == 'asdfghjkliw\n'
    assert solve('udggmyop ze\n') == 'udggmyopz\n'
    assert solve('fapkdme rtzxovx\n') == 'fapkdmer\n'
    assert solve('mybiqxmnqq l\n') == 'ml\n'
    assert solve('dtbqya fyyymv\n') == 'df\n'
    assert solve('fyclu zokbxiahao\n') == 'fycluz\n'
    assert solve('qngatnviv rdych\n') == 'qngar\n'
    assert solve('ttvnhrnng lqkfulhrn\n') == 'tl\n'
    assert solve('fya fgx\n') == 'ff\n'
    assert solve('nuis zvjjqlre\n') == 'nuisz\n'
    assert solve('ly qtsmze\n') == 'lq\n'
    assert solve('d kgfpjsurfw\n') == 'dk\n'
    assert solve('lwli ewrpu\n') == 'le\n'
    assert solve('rr wldsfubcs\n') == 'rrw\n'
    print('OK')

if __name__ == '__main__':
    main()
