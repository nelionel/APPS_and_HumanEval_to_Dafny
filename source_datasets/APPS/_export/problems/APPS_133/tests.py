import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 3\n') == '7'
    assert solve('2 2\n') == '9'
    assert solve('1000000000 1000000000\n') == '751201557'
    assert solve('489132389 96\n') == '496937'
    assert solve('462817723 208\n') == '886407548'
    assert solve('10 415749054\n') == '763222305'
    assert solve('185182737 683516583\n') == '568113155'
    assert solve('1 1\n') == '1'
    assert solve('67 445057511\n') == '687331027'
    assert solve('53 710974288\n') == '739543572'
    assert solve('766313215 146\n') == '577417399'
    assert solve('483378560 249\n') == '400296687'
    assert solve('294440070 297\n') == '391755258'
    assert solve('22 346212760\n') == '70690719'
    assert solve('214 70\n') == '57768876'
    assert solve('498 36\n') == '238608733'
    assert solve('243 155\n') == '872572138'
    assert solve('911 144\n') == '588180251'
    assert solve('1208 1429\n') == '809533438'
    assert solve('362 1464\n') == '76973162'
    print('OK')

if __name__ == '__main__':
    main()
