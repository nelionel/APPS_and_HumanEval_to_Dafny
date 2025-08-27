import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\nab\nde\naj\n') == '47\n'
    assert solve('5\nabcdef\nghij\nbdef\naccbd\ng\n') == '136542\n'
    assert solve('3\naa\njj\naa\n') == '44\n'
    assert solve('9\na\nb\nc\nd\nf\ng\nh\ni\nj\n') == '45\n'
    assert solve('5\nbdgbh\nadi\naa\ngjh\ngh\n') == '10824\n'
    assert solve('6\nchafj\nabhj\nfhe\nhfbd\njifgg\ng\n') == '42773\n'
    assert solve('1\nh\n') == '1\n'
    assert solve('7\nffh\nfhec\nfbchc\ng\ndfbhi\ncdbdi\ni\n') == '64995\n'
    assert solve('8\ne\nbhbib\nj\ndgb\njjbgb\nei\ndggbdh\nhfbbfj\n') == '429631\n'
    assert solve('10\ncf\ncha\nceiab\ng\naajac\ndj\nhe\ni\nhjfg\nhdcgcb\n') == '198795\n'
    assert solve('50\ng\nha\nhd\ndi\nac\nfdhhb\ng\nhgeag\nafafb\nb\nb\najjj\ncaiadi\nhciifa\nhb\ncaih\ncdbbi\ngjff\nbfe\neddci\ndijfie\nacjj\nef\ng\njdc\nahg\ne\nhbbh\ncdc\njifdc\ne\nffaehj\nhjhi\ng\neag\nfbbc\nchg\njhahfg\nbb\njd\njchh\nbefifj\nejac\ne\nh\njfhb\nedhe\nf\nag\nca\n') == '2673136\n'
    assert solve('31\na\na\na\na\na\na\na\na\na\na\na\na\na\na\na\na\na\na\na\na\na\na\na\na\na\na\na\na\na\na\nbc\n') == '50\n'
    assert solve('9\nb\nc\nd\ne\nf\ng\nh\ni\nj\n') == '45\n'
    assert solve('8\nb\nc\nd\nf\ng\nh\ni\nj\n') == '36\n'
    assert solve('8\nb\nce\necc\nf\ng\nh\ni\nj\n') == '176\n'
    assert solve('2\nababa\nbabaa\n') == '33332\n'
    assert solve('3\nabcbbc\nababab\nbcbbaa\n') == '443643\n'
    assert solve('3\nbb\nj\nc\n') == '16\n'
    assert solve('3\nj\ng\ng\n') == '4\n'
    assert solve('3\nbef\ncjff\nhi\n') == '1332\n'
    print('OK')

if __name__ == '__main__':
    main()
