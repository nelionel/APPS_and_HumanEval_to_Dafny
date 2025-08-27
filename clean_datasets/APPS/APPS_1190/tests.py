import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 1 2 1\n') == '12\n'
    assert solve('2 2 1 2\n') == '16\n'
    assert solve('1 1 1 1\n') == '10\n'
    assert solve('1 50 1 50\n') == '206\n'
    assert solve('6 4 2 7\n') == '38\n'
    assert solve('100000000 100000000 99999999 100000000\n') == '600000004\n'
    assert solve('100000000 1 100000000 1\n') == '200000008\n'
    assert solve('19661988 30021918 8795449 27534575\n') == '154436966\n'
    assert solve('98948781 84140283 95485812 84557929\n') == '535293990\n'
    assert solve('47 40 42 49\n') == '276\n'
    assert solve('18 3 8 15\n') == '76\n'
    assert solve('49 45 49 46\n') == '284\n'
    assert solve('50 50 50 50\n') == '304\n'
    assert solve('24 25 16 38\n') == '178\n'
    assert solve('23 1 12 2\n') == '56\n'
    assert solve('1000000 1000000 1000000 1000000\n') == '6000004\n'
    assert solve('1000000 1000000 999999 1000000\n') == '6000004\n'
    assert solve('1000000 1 1000000 1\n') == '2000008\n'
    assert solve('672810 797124 51792 404095\n') == '3748062\n'
    assert solve('960051 866743 887923 926936\n') == '5507464\n'
    print('OK')

if __name__ == '__main__':
    main()
