import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n4\n') == '1\n'
    assert solve('101\n99\n') == '2\n'
    assert solve('5\n10\n') == '9\n'
    assert solve('1\n2\n') == '1\n'
    assert solve('1\n1000\n') == '250000\n'
    assert solve('999\n1000\n') == '1\n'
    assert solve('1000\n999\n') == '1\n'
    assert solve('1000\n1\n') == '250000\n'
    assert solve('2\n1\n') == '1\n'
    assert solve('2\n999\n') == '249001\n'
    assert solve('2\n998\n') == '248502\n'
    assert solve('999\n2\n') == '249001\n'
    assert solve('998\n2\n') == '248502\n'
    assert solve('2\n1000\n') == '249500\n'
    assert solve('1000\n2\n') == '249500\n'
    assert solve('1\n999\n') == '249500\n'
    assert solve('999\n1\n') == '249500\n'
    assert solve('188\n762\n') == '82656\n'
    assert solve('596\n777\n') == '8281\n'
    assert solve('773\n70\n') == '123904\n'
    print('OK')

if __name__ == '__main__':
    main()
