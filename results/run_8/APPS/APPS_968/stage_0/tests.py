import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\ngennady korotkevich\npetr mitrichev\ngaoyuan chen\n1 2 3\n') == 'NO\n'
    assert solve('3\ngennady korotkevich\npetr mitrichev\ngaoyuan chen\n3 1 2\n') == 'YES\n'
    assert solve('2\ngalileo galilei\nnicolaus copernicus\n2 1\n') == 'YES\n'
    assert solve('10\nrean schwarzer\nfei claussell\nalisa reinford\neliot craig\nlaura arseid\njusis albarea\nmachias regnitz\nsara valestin\nemma millstein\ngaius worzel\n1 2 3 4 5 6 7 8 9 10\n') == 'NO\n'
    assert solve('10\nrean schwarzer\nfei claussell\nalisa reinford\neliot craig\nlaura arseid\njusis albarea\nmachias regnitz\nsara valestin\nemma millstein\ngaius worzel\n2 4 9 6 5 7 1 3 8 10\n') == 'YES\n'
    assert solve('1\na b\n1\n') == 'YES\n'
    assert solve('6\na b\nc d\ne f\ng h\ni j\nk l\n1 2 3 4 5 6\n') == 'YES\n'
    assert solve('6\na b\nc d\ne f\ng h\ni j\nk l\n1 2 3 4 6 5\n') == 'NO\n'
    assert solve('6\na l\nb k\nc j\nd i\ne h\nf g\n1 3 5 2 4 6\n') == 'NO\n'
    assert solve('6\na l\nb k\nc j\nd i\ne h\nf g\n1 3 5 6 4 2\n') == 'YES\n'
    assert solve('5\nofxaenogpwskpjjo baoqtoeskrwjfm\nqtcmjzkvsoiwyuifmxu yrjjtmszpsuaaneetn\nvcuwolwntm lpfsjemzppwqgh\npiopqgktjlsg ncufxflxyzvwsaftiyd\ngxjkoxyzznwjrs clnohbgotljvqkmcjs\n5 1 4 2 3\n') == 'YES\n'
    assert solve('6\nzfnkpxaavrcvqhhkclcuiswawpghlqrlq wnvbzhvsjozlkwxowcvyclmehjkkvkxin\nzkxkvlnovnloxjdydujkjydaegzjypsgrzq dmiilhmkspokltabpvwalijhlitbfp\nldfbfggqsdqethdgkmbcwloluguxiluqjyr fewoondewvndcxticvpiqnvvdhsnzfd\nepokfmixjnawdfgkmqlcyirxuprrvudh xvijbdzqdyjwsyhjucytuxrxuiynxf\nxntrjusjwbfemnysqrloflcmuiiqxdwviaux vxwmfeyzhfiakbcaiidklvglxdxizbd\nyuamigghgdczicqjkhgfwahorgdocgwdjif nlnfwetlhwknpsfemhyotmycdbgdcbvws\n4 3 5 6 2 1\n') == 'NO\n'
    assert solve('1\nno np\n1\n') == 'YES\n'
    assert solve('5\naab aac\naad aae\naaf aag\naah aai\naaj aak\n5 4 3 2 1\n') == 'NO\n'
    assert solve('4\na b\nc d\nz e\nf g\n1 2 3 4\n') == 'YES\n'
    assert solve('2\naab aac\naa aaa\n1 2\n') == 'NO\n'
    assert solve('3\nf a\ng b\nc d\n1 2 3\n') == 'YES\n'
    assert solve('2\na b\nx y\n2 1\n') == 'NO\n'
    assert solve('3\na b\nz c\nd e\n1 2 3\n') == 'YES\n'
    assert solve('2\naa ab\nax ay\n2 1\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
