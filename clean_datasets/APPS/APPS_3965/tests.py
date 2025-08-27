import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n2 2 3\nintel\ncode\nch allenge\n') == 'YES\n'
    assert solve('4\n1 2 3 1\na\nbcdefghi\njklmnopqrstu\nvwxyz\n') == 'NO\n'
    assert solve('4\n13 11 15 15\nto be or not to be that is the question\nwhether tis nobler in the mind to suffer\nthe slings and arrows of outrageous fortune\nor to take arms against a sea of troubles\n') == 'YES\n'
    assert solve('5\n2 2 1 1 1\nfdbie\naaj\ni\ni n\nshi\n') == 'YES\n'
    assert solve('5\n2 11 10 7 9\nhy of\nyur pjyacbatdoylojayu\nemd ibweioiimyxya\nyocpyivudobua\nuiraueect impxqhzpty e\n') == 'NO\n'
    assert solve('5\n6 9 7 3 10\nabtbdaa\nom auhz ub iaravozegs\ncieulibsdhj ufki\nadu pnpurt\nh naony i jaysjsjxpwuuc\n') == 'NO\n'
    assert solve('2\n26 35\ngouojxaoobw iu bkaadyo degnjkubeabt kbap thwki dyebailrhnoh ooa\npiaeaebaocptyswuc wezesazipu osebhaonouygasjrciyiqaejtqsioubiuakg umynbsvw xpfqdwxo\n') == 'NO\n'
    assert solve('5\n1 0 0 1 1\ngqex\nw\nh\nzsvu\nqcqd\n') == 'NO\n'
    assert solve('5\n0 0 0 0 0\njtv\nl\nqg\ntp\nfgd\n') == 'YES\n'
    assert solve('10\n0 0 0 0 0 0 0 0 0 0\nj t fr\nn\nnhcgx\np\nmb hmhtz\ndbjc\ncwdxj\nn j whkbt\nzk m cwh\nqr n\n') == 'YES\n'
    assert solve('5\n4 5 1 0 0\noa\nqfohq\ni l\naik\nx\n') == 'NO\n'
    assert solve('10\n2 9 0 3 2 4 1 2 4 2\nxtwl oy\nafgeju fi\nr hy\nddsowagw\nxoredo f\nwufnxy k uh\nod\nlejrinw\nsueecohfjl\nedufg\n') == 'NO\n'
    assert solve('10\n1 1 0 0 0 4 0 4 0 0\na bn\nhnwss f\nd s bn\nbdzxzgsxq\nghh v\neimblv i er\nca kn k\nzm ffc zcb\nn\nz hkhvfkwhg\n') == 'NO\n'
    assert solve('5\n0 10 6 6 0\nfgthrxst\nsohnweymewnnmbobj\nj\nfwwt acdtfvkpv khbxokn\nhndovkkgfhnhqod\n') == 'NO\n'
    assert solve('5\n3 2 2 4 2\ni yu\niu\noa\naiio\nuo\n') == 'YES\n'
    assert solve('5\n11 12 11 4 6\nuuuayoiaoiy\nuaiee iai eieu\nooayaayeuee\noii o\noea uuo\n') == 'YES\n'
    assert solve('3\n2 3 2\nintel\ncode\nch allenge\n') == 'NO\n'
    assert solve('2\n1 2\ncode\na\n') == 'NO\n'
    assert solve('2\n1 1\nbababa\nbababa\n') == 'NO\n'
    assert solve('1\n1\naa\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
