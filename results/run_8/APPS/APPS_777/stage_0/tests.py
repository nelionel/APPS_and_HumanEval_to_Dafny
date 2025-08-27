import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('a\n') == '51\n'
    assert solve('hi\n') == '76\n'
    assert solve('y\n') == '51\n'
    assert solve('kgan\n') == '126\n'
    assert solve('zoabkyuvus\n') == '276\n'
    assert solve('spyemhyznjieyhhbk\n') == '451\n'
    assert solve('xulsyfkuizjauadjjopu\n') == '526\n'
    assert solve('e\n') == '51\n'
    assert solve('zv\n') == '76\n'
    assert solve('jgv\n') == '101\n'
    assert solve('zsfo\n') == '126\n'
    assert solve('jselr\n') == '151\n'
    assert solve('dwemig\n') == '176\n'
    assert solve('mddoxsf\n') == '201\n'
    assert solve('jgirkrmi\n') == '226\n'
    assert solve('spkxurcum\n') == '251\n'
    assert solve('fykkiubdkt\n') == '276\n'
    assert solve('fznbcxsxygs\n') == '301\n'
    assert solve('qcrvrdqcbtou\n') == '326\n'
    assert solve('qktrbjzrqgmlr\n') == '351\n'
    print('OK')

if __name__ == '__main__':
    main()
