import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n') == '3\n'
    assert solve('109109109109109109\n') == '109109108641970782\n'
    assert solve('1\n') == '1\n'
    assert solve('1000000000000000000\n') == '999999998585786440\n'
    assert solve('11200\n') == '11052\n'
    assert solve('124503869\n') == '124488091\n'
    assert solve('1312150450968416\n') == '1312150399740487\n'
    assert solve('15630162310904\n') == '15630156719813\n'
    assert solve('19228110662\n') == '19227914561\n'
    assert solve('2\n') == '1\n'
    assert solve('252509054433933446\n') == '252509053723287187\n'
    assert solve('27596462479\n') == '27596227549\n'
    assert solve('3\n') == '2\n'
    assert solve('335408917861648771\n') == '335408917042614075\n'
    assert solve('39435\n') == '39156\n'
    assert solve('5\n') == '3\n'
    assert solve('522842184971407774\n') == '522842183948820679\n'
    assert solve('55074593704796560\n') == '55074593372909251\n'
    assert solve('5952398887941493\n') == '5952398778832386\n'
    assert solve('5952398887941494\n') == '5952398778832386\n'
    print('OK')

if __name__ == '__main__':
    main()
