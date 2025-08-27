import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('12 18\n') == '3\n'
    assert solve('420 660\n') == '4\n'
    assert solve('1 2019\n') == '1\n'
    assert solve('250877914575 260158260522\n') == '2\n'
    assert solve('540024979445 116602436426\n') == '2\n'
    assert solve('917861648772 917861648772\n') == '4\n'
    assert solve('362476193838 609619053273\n') == '4\n'
    assert solve('369942815550 924857038875\n') == '7\n'
    assert solve('359120361600 390691501200\n') == '7\n'
    assert solve('172879106400 22911688800\n') == '8\n'
    assert solve('924615291600 320518598400\n') == '8\n'
    assert solve('676725915336 157815925128\n') == '3\n'
    assert solve('293318625600 565685920800\n') == '9\n'
    assert solve('642507465600 642507465600\n') == '10\n'
    assert solve('963761198400 963761198400\n') == '10\n'
    assert solve('1 1\n') == '1\n'
    assert solve('1000000000000 1000000000000\n') == '3\n'
    assert solve('200560490130 200560490130\n') == '12\n'
    assert solve('549755813888 549755813888\n') == '2\n'
    assert solve('847288609443 847288609443\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
