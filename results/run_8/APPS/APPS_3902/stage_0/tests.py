import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('abacabaca\n') == '3\naca\nba\nca\n'
    assert solve('abaca\n') == '0\n'
    assert solve('gzqgchv\n') == '1\nhv\n'
    assert solve('iosdwvzerqfi\n') == '9\ner\nerq\nfi\nqfi\nrq\nvz\nvze\nze\nzer\n'
    assert solve('oawtxikrpvfuzugjweki\n') == '25\neki\nfu\nfuz\ngj\ngjw\nik\nikr\njw\njwe\nki\nkr\nkrp\npv\npvf\nrp\nrpv\nug\nugj\nuz\nuzu\nvf\nvfu\nwe\nzu\nzug\n'
    assert solve('abcdexyzzzz\n') == '5\nxyz\nyz\nyzz\nzz\nzzz\n'
    assert solve('affviytdmexpwfqplpyrlniprbdphrcwlboacoqec\n') == '67\nac\naco\nbd\nbdp\nbo\nboa\nco\ncoq\ncw\ncwl\ndm\ndme\ndp\ndph\nec\nex\nexp\nfq\nfqp\nhr\nhrc\nip\nipr\nlb\nlbo\nln\nlni\nlp\nlpy\nme\nmex\nni\nnip\noa\noac\noq\nph\nphr\npl\nplp\npr\nprb\npw\npwf\npy\npyr\nqec\nqp\nqpl\nrb\nrbd\nrc\nrcw\nrl\nrln\ntd\ntdm\nwf\nwfq\nwl\nwlb\nxp\nxpw\nyr\nyrl\nyt\nytd\n'
    assert solve('lmnxtobrknqjvnzwadpccrlvisxyqbxxmghvl\n') == '59\nad\nadp\nbr\nbrk\nbx\nbxx\ncc\nccr\ncr\ncrl\ndp\ndpc\ngh\nhvl\nis\nisx\njv\njvn\nkn\nknq\nlv\nlvi\nmg\nmgh\nnq\nnqj\nnz\nnzw\nob\nobr\npc\npcc\nqb\nqbx\nqj\nqjv\nrk\nrkn\nrl\nrlv\nsx\nsxy\nvi\nvis\nvl\nvn\nvnz\nwa\nwad\nxm\nxmg\nxx\nxxm\nxy\nxyq\nyq\nyqb\nzw\nzwa\n'
    assert solve('hzobjysjhbebobkoror\n') == '20\nbe\nbeb\nbko\nbo\nbob\neb\nebo\nhb\nhbe\njh\njhb\nko\nkor\nob\nor\nror\nsj\nsjh\nys\nysj\n'
    assert solve('glaoyryxrgsysy\n') == '10\ngs\ngsy\nrgs\nry\nryx\nsy\nxr\nysy\nyx\nyxr\n'
    assert solve('aaaaaxyxxxx\n') == '5\nxx\nxxx\nxyx\nyx\nyxx\n'
    assert solve('aaaaax\n') == '0\n'
    assert solve('aaaaaxx\n') == '1\nxx\n'
    assert solve('aaaaaaa\n') == '1\naa\n'
    assert solve('aaaaaxxx\n') == '2\nxx\nxxx\n'
    assert solve('aaaaayxx\n') == '2\nxx\nyxx\n'
    assert solve('aaaaaxyz\n') == '2\nxyz\nyz\n'
    assert solve('aaaaaxyxy\n') == '2\nxy\nyxy\n'
    assert solve('aaaxyyxyy\n') == '3\nxyy\nyx\nyy\n'
    assert solve('aaaaaxxxxxx\n') == '2\nxx\nxxx\n'
    print('OK')

if __name__ == '__main__':
    main()
