import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('........\n........\n.B....B.\n....W...\n........\n..W.....\n........\n........\n') == 'A\n'
    assert solve('..B.....\n..W.....\n......B.\n........\n.....W..\n......B.\n........\n........\n') == 'B\n'
    assert solve('.BB.B.B.\nB..B..B.\n.B.BB...\nBB.....B\nBBB....B\nB..BB...\nBB.B...B\n....WWW.\n') == 'B\n'
    assert solve('..BB....\n........\nWW.W..WW\nW...W...\n.W...W..\n.W..W.WW\nW.....WW\nWW......\n') == 'A\n'
    assert solve('BB....B.\nB.....B.\n.....B..\n..B...BB\n.W.BWBWB\n....W...\nWW.WWW..\n....W...\n') == 'B\n'
    assert solve('B.B.BB.B\nW.WWW.WW\n.WWWWW.W\nW.BB.WBW\n.W..BBWB\nBB.WWBBB\n.W.W.WWB\nWWW..WW.\n') == 'A\n'
    assert solve('BB..BB..\nBW.W.W.B\n..B.....\n.....BB.\n.B..B..B\n........\n...BB.B.\nW.WWWW.W\n') == 'A\n'
    assert solve('BB......\nW....BBW\n........\n.B.B.BBB\n....BB..\nB....BB.\n...WWWW.\n....WW..\n') == 'A\n'
    assert solve('.B.B..B.\nB.B....B\n...B.B.B\n..B.W..B\n.BBB.B.B\nB.BB.B.B\nBB..BBBB\nW.W.W.WW\n') == 'B\n'
    assert solve('..BB....\n.B.B.B.B\n..B.B...\n..B..B.B\nWWWBWWB.\n.BB...B.\n..BBB...\n......W.\n') == 'B\n'
    assert solve('..BB....\n.WBWBWBB\n.....BBB\n..WW....\n.W.W...W\nWWW...W.\n.W....W.\nW...W.W.\n') == 'A\n'
    assert solve('B...BB..\nWWBBW.BB\n.W.W....\nWWWW....\nW....W..\nW..WW...\n...W....\nWW.W....\n') == 'A\n'
    assert solve('B..BB..B\n..B.B...\nBW..BBW.\n...B.BBB\n.B..BB..\n..B.B.BB\n........\n........\n') == 'A\n'
    assert solve('....BB..\nBB......\n.B.....B\nWW..WWW.\n...BB.B.\nB...BB..\n..W..WWW\n...W...W\n') == 'B\n'
    assert solve('B...BBBB\n...BBB..\nBBWBWW.W\n.B..BB.B\nW..W..WW\nW.WW....\n........\nWW.....W\n') == 'A\n'
    assert solve('.BB..B..\n.B.....B\n.B......\n.B...B..\n.......B\n.WWB.WWB\nW.....W.\n...W....\n') == 'B\n'
    assert solve('.B......\n.B....B.\n...W....\n......W.\nW.WWWW.W\nW.WW....\n..WWW...\n..W...WW\n') == 'A\n'
    assert solve('B.......\nBBB.....\n.B....B.\n.W.BWB.W\n......B.\nW..WW...\n...W....\nW...W..W\n') == 'A\n'
    assert solve('.B......\n.B...B.B\n.B..B.BB\nW.......\n..W.....\n..WWW...\n.......W\n........\n') == 'A\n'
    assert solve('.....B..\n........\n........\n.BB..B..\n..BB....\n........\n....WWW.\n......W.\n') == 'B\n'
    print('OK')

if __name__ == '__main__':
    main()
