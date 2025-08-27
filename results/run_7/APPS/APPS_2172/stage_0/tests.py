import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 3\ncodeforces codesecrof\ncontest round\nletter message\ncodeforces contest letter contest\n') == 'codeforces round letter round\n'
    assert solve('5 3\njoll wuqrd\neuzf un\nhbnyiyc rsoqqveh\nhbnyiyc joll joll euzf joll\n') == 'hbnyiyc joll joll un joll\n'
    assert solve('5 5\nqueyqj f\nb vn\ntabzvk qpfzoqx\nytnyonoc hnxsd\njpggvr lchinjmt\nqueyqj jpggvr b ytnyonoc b\n') == 'f jpggvr b hnxsd b\n'
    assert solve('10 22\nazbrll oen\ngh vdyayei\njphveblohx vfglv\nmfyxib jepnvhcuwo\nrpikazqj uam\nl rx\nokjenof qpnyi\nj tixqrno\nod itozmfct\nikkdxmirx ev\nqexftojc p\nkdazb zjs\nmbk ykvqjrxaxu\nhbcwhouzq pwt\nmirpsz zfaegpl\nuhkkvcj rlvwj\nef iqnnwtolrc\npjzfcpmeag ecdayth\nsa qcthz\ncbfhfxi qrnbvdryz\nwqel tj\natx smkbid\nef hbcwhouzq cbfhfxi hbcwhouzq mirpsz cbfhfxi cbfhfxi okjenof pjzfcpmeag kdazb\n') == 'ef pwt cbfhfxi pwt mirpsz cbfhfxi cbfhfxi qpnyi ecdayth zjs\n'
    assert solve('1 1\namit am\namit\n') == 'am\n'
    assert solve('1 1\na c\na\n') == 'a\n'
    print('OK')

if __name__ == '__main__':
    main()
