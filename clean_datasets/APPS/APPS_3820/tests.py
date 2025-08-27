import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6 10\ncode*s\ncodeforces\n') == 'YES\n'
    assert solve('6 5\nvk*cup\nvkcup\n') == 'YES\n'
    assert solve('1 1\nv\nk\n') == 'NO\n'
    assert solve('9 6\ngfgf*gfgf\ngfgfgf\n') == 'NO\n'
    assert solve('5 102\neyw*y\neywsnxcwslfyiqbbeoaawtmioksfdndptxxcwzfmrpcixjbzvicijofjrbcvzaedglifuoczgjlqylddnsvsjfmfsccxbdveqguyfk\n') == 'NO\n'
    assert solve('1 17\n*\nthisisabadproblem\n') == 'YES\n'
    assert solve('3 2\nr*p\nrp\n') == 'YES\n'
    assert solve('5 2\ns*pjd\nsd\n') == 'NO\n'
    assert solve('4 2\nlq*e\nle\n') == 'NO\n'
    assert solve('6 2\nmv*mqs\nms\n') == 'NO\n'
    assert solve('4 4\na*ba\nayba\n') == 'YES\n'
    assert solve('3 4\na*o\naqro\n') == 'YES\n'
    assert solve('2 4\n*a\nbkga\n') == 'YES\n'
    assert solve('5 4\nzem*o\nzemo\n') == 'YES\n'
    assert solve('7 4\nec*aqro\naqro\n') == 'NO\n'
    assert solve('4 4\nb*af\nbkga\n') == 'NO\n'
    assert solve('1 1\n*\na\n') == 'YES\n'
    assert solve('1 1\na\na\n') == 'YES\n'
    assert solve('1 1\nb\na\n') == 'NO\n'
    assert solve('2 1\n*z\nz\n') == 'YES\n'
    print('OK')

if __name__ == '__main__':
    main()
