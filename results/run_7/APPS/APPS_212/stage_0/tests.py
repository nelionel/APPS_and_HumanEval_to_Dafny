import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3454\n') == 'YES\n344\n'
    assert solve('10\n') == 'YES\n0\n'
    assert solve('111111\n') == 'NO\n'
    assert solve('8996988892\n') == 'YES\n8\n'
    assert solve('5555555555\n') == 'NO\n'
    assert solve('1\n') == 'NO\n'
    assert solve('8147522776919916277306861346922924221557534659480258977017038624458370459299847590937757625791239188\n') == 'YES\n8\n'
    assert solve('8\n') == 'YES\n8\n'
    assert solve('14\n') == 'NO\n'
    assert solve('2363\n') == 'NO\n'
    assert solve('3554\n') == 'NO\n'
    assert solve('312\n') == 'YES\n32\n'
    assert solve('7674\n') == 'YES\n64\n'
    assert solve('126\n') == 'YES\n16\n'
    assert solve('344\n') == 'YES\n344\n'
    assert solve('976\n') == 'YES\n96\n'
    assert solve('3144\n') == 'YES\n344\n'
    assert solve('1492\n') == 'YES\n192\n'
    assert solve('1000\n') == 'YES\n0\n'
    assert solve('303\n') == 'YES\n0\n'
    print('OK')

if __name__ == '__main__':
    main()
