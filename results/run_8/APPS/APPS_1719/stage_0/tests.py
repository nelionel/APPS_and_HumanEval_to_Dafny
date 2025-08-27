import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n') == '61\n'
    assert solve('4\n') == '230\n'
    assert solve('100\n') == '388130742\n'
    assert solve('5\n') == '865\n'
    assert solve('6\n') == '3247\n'
    assert solve('11\n') == '2414454\n'
    assert solve('18\n') == '261943303\n'
    assert solve('26\n') == '858533109\n'
    assert solve('50\n') == '113468411\n'
    assert solve('90\n') == '252858375\n'
    assert solve('97\n') == '329869205\n'
    assert solve('98\n') == '616680192\n'
    assert solve('99\n') == '597534442\n'
    print('OK')

if __name__ == '__main__':
    main()
