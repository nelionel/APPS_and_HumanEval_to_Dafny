import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n11\n') == '1\n'
    assert solve('3\n99\n') == '0\n'
    assert solve('10\n5205602270\n') == '0\n'
    assert solve('70\n3326631213\n') == '6\n'
    assert solve('200\n1000000010000000000000000000010000000000000001000001000000000000000000000000000000000000000000000000\n') == '22\n'
    assert solve('500\n1899337170458531693764539600958943248270674811247191310452938511077656066239840703432499357537079035\n') == '6\n'
    assert solve('700\n9307216756404590162143344901558545760612901767837570518638460182990196397856220673189163417019781185\n') == '32\n'
    assert solve('900\n7570423817272967027553082464863962024635217372307919506594193055572300657732661146354209508997483330\n') == '91\n'
    assert solve('18\n900\n') == '1\n'
    assert solve('23\n12138\n') == '1\n'
    assert solve('16\n333\n') == '2\n'
    assert solve('3\n12\n') == '0\n'
    assert solve('3\n111\n') == '0\n'
    assert solve('1\n100\n') == '0\n'
    assert solve('17\n89\n') == '0\n'
    assert solve('18\n99\n') == '0\n'
    assert solve('42\n97779\n') == '2\n'
    assert solve('2\n11\n') == '0\n'
    assert solve('6\n33\n') == '0\n'
    assert solve('45\n23456\n') == '5\n'
    print('OK')

if __name__ == '__main__':
    main()
