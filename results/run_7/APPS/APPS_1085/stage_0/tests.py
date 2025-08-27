import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\n') == '3\n'
    assert solve('3141\n') == '13\n'
    assert solve('314159265358\n') == '9\n'
    assert solve('1000000000000\n') == '266\n'
    assert solve('642507465600\n') == '12\n'
    assert solve('2\n') == '1\n'
    assert solve('4294967296\n') == '37\n'
    assert solve('260522\n') == '9\n'
    assert solve('914575\n') == '8\n'
    assert solve('436426\n') == '37\n'
    assert solve('540024979445\n') == '12\n'
    assert solve('917861648772\n') == '7\n'
    assert solve('962623690081\n') == '96\n'
    assert solve('523968956449\n') == '385\n'
    assert solve('145329450841\n') == '289\n'
    assert solve('2106351025\n') == '42\n'
    assert solve('1056315001\n') == '161\n'
    assert solve('953519049290\n') == '4\n'
    assert solve('512385387722\n') == '4\n'
    assert solve('32245025762\n') == '28\n'
    print('OK')

if __name__ == '__main__':
    main()
