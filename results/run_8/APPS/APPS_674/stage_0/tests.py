import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\nmail\nai\nlru\ncf\n') == 'cfmailru\n'
    assert solve('3\nkek\npreceq\ncheburek\n') == 'NO\n'
    assert solve('1\nz\n') == 'z\n'
    assert solve('2\nab\nba\n') == 'NO\n'
    assert solve('2\nac\nbc\n') == 'NO\n'
    assert solve('2\ncd\nce\n') == 'NO\n'
    assert solve('2\nca\ncb\n') == 'NO\n'
    assert solve('2\ndc\nec\n') == 'NO\n'
    assert solve('26\nhw\nwb\nba\nax\nxl\nle\neo\nod\ndj\njt\ntm\nmq\nqf\nfk\nkn\nny\nyz\nzr\nrg\ngv\nvc\ncs\nsi\niu\nup\nph\n') == 'NO\n'
    assert solve('25\nsw\nwt\nc\nl\nyo\nag\nz\nof\np\nmz\nnm\nui\nzs\nj\nq\nk\ngd\nb\nen\nx\ndv\nty\nh\nr\nvu\n') == 'agdvuibcenmzswtyofhjklpqrx\n'
    assert solve('2\naz\nzb\n') == 'azb\n'
    assert solve('26\nl\nq\nb\nk\nh\nf\nx\ny\nj\na\ni\nu\ns\nd\nc\ng\nv\nw\np\no\nm\nt\nr\nz\nn\ne\n') == 'abcdefghijklmnopqrstuvwxyz\n'
    assert solve('76\namnctposz\nmnctpos\nos\nu\ne\nam\namnc\neamnctpo\nl\nx\nq\nposzq\neamnc\nctposzq\nctpos\nmnc\ntpos\namnctposzql\ntposzq\nmnctposz\nnctpos\nctposzql\namnctpos\nmnct\np\nux\nposzql\ntpo\nmnctposzql\nmnctp\neamnctpos\namnct\ntposzql\nposz\nz\nct\namnctpo\noszq\neamnct\ntposz\ns\nmn\nn\nc\noszql\npo\no\nmnctposzq\nt\namnctposzq\nnctposzql\nnct\namn\neam\nctp\nosz\npos\nmnctpo\nzq\neamnctposzql\namnctp\nszql\neamn\ntp\nzql\na\nea\nql\nsz\neamnctposz\nnctpo\nctposz\nm\nnctposz\nnctp\nnc\n') == 'eamnctposzqlux\n'
    assert solve('75\nqsicaj\nd\nnkmd\ndb\ntqsicaj\nm\naje\nftqsicaj\ncaj\nftqsic\ntqsicajeh\nic\npv\ny\nho\nicajeho\nc\ns\nb\nftqsi\nmdb\ntqsic\ntqs\nsi\nnkmdb\njeh\najeho\nqs\ntqsicajeho\nje\nwp\njeho\neh\nwpv\nh\no\nyw\nj\nv\ntqsicaje\nftqsicajeho\nsica\ncajeho\nqsic\nqsica\na\nftqsicajeh\nn\ntqsi\nicajeh\nsic\ne\nqsicaje\ncajeh\nca\nft\nsicajeho\najeh\ncaje\nqsicajeho\nsicaje\nftqsicaje\nsicajeh\nftqsica\nica\nkm\nqsicajeh\naj\ni\ntq\nmd\nkmdb\nkmd\ntqsica\nnk\n') == 'ftqsicajehonkmdbywpv\n'
    assert solve('16\nngv\nng\njngvu\ng\ngv\nvu\ni\nn\njngv\nu\nngvu\njng\njn\nl\nj\ngvu\n') == 'ijngvul\n'
    assert solve('33\naqzwlyfjcuktsr\ngidpnvaqzwlyfj\nvaqzwlyf\npnvaqzwlyfjcuktsrbx\njcuktsrbxme\nuktsrb\nhgidpnvaqzw\nvaqzwlyfjcu\nhgid\nvaqzwlyfjcukts\npnvaqzwl\npnvaqzwlyfj\ngidpnvaqzwlyfjcukt\naqzwlyfjcuktsrbxme\ngidpnvaqzwlyfjcuktsrb\naqzw\nlyfjcuktsrbxme\nrbxm\nwlyfjcukt\npnvaqzwlyfjcuktsr\nnvaqzwly\nd\nzwlyf\nhgidpnva\ngidpnvaqzwlyfjcuktsrbxm\ngidpn\nfjcuktsrbxmeo\nfjcuktsrbx\ngidpnva\nzwlyfjc\nrb\ntsrbxm\ndpnvaqzwlyfjcuktsrbxm\n') == 'hgidpnvaqzwlyfjcuktsrbxmeo\n'
    assert solve('15\nipxh\nipx\nr\nxh\ncjr\njr\np\nip\ncj\ni\nx\nhi\nc\nh\npx\n') == 'NO\n'
    assert solve('51\np\nsu\nbpxh\nx\nxhvacdy\nqosuf\ncdy\nbpxhvacd\nxh\nbpxhv\nf\npxh\nhva\nhvac\nxhva\nos\ns\ndy\nqo\nv\nq\na\nbpxhvacdy\nxhv\nqosu\nyb\nacdy\nu\npxhvacd\nc\nvacdy\no\nuf\nxhvacd\nvac\nbpx\nacd\nbp\nhvacdy\nsuf\nbpxhvac\ncd\nh\npxhva\nhv\npxhv\nosu\nd\ny\nxhvac\npxhvacdy\n') == 'NO\n'
    assert solve('20\nckdza\nw\ntvylck\nbqtv\ntvylckd\nos\nbqtvy\nrpx\nzaj\nrpxebqtvylckdzajfmi\nbqtvylckdzajf\nvylc\ntvyl\npxebq\nf\npxebqtv\nlckdza\nwnh\ns\npxe\n') == 'osrpxebqtvylckdzajfmiwnh\n'
    assert solve('25\nza\nb\nc\nd\ne\nf\ng\nh\ni\nj\nk\nl\nm\nn\no\np\nr\ns\nt\nu\nv\nw\nx\ny\nz\n') == 'bcdefghijklmnoprstuvwxyza\n'
    print('OK')

if __name__ == '__main__':
    main()
