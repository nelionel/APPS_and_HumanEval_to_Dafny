import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 11\n') == '3'
    assert solve('6 16\n') == '3'
    assert solve('14 28\n') == '2'
    assert solve('5 29\n') == '6'
    assert solve('10 24\n') == '3'
    assert solve('1 30\n') == '30'
    assert solve('14969 66991573\n') == '4476'
    assert solve('1 1000000000\n') == '1000000000'
    assert solve('100000 1\n') == '1'
    assert solve('10 46\n') == '5'
    assert solve('11 35\n') == '4'
    assert solve('12 45\n') == '4'
    assert solve('15 34\n') == '3'
    assert solve('31859 629091638\n') == '19747'
    assert solve('15666 689919612\n') == '44040'
    assert solve('90681 254480989\n') == '2807'
    assert solve('69018 523197828\n') == '7581'
    assert solve('1352 434805201\n') == '321602'
    assert solve('73439 384841883\n') == '5241'
    assert solve('42482 352232377\n') == '8292'
    print('OK')

if __name__ == '__main__':
    main()
