import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n1 1 2\n2 10 4\n5 2 3\n3 2 2\n') == 'OBEY\nREBEL\nOBEY\nOBEY\n'
    assert solve('5\n1 1000000000 999999998\n1 1000000000 999999999\n1 1000000000 1000000000\n1000000000 1000000000 2\n1000000000 1000000000 1000000000\n') == 'REBEL\nREBEL\nOBEY\nOBEY\nOBEY\n'
    assert solve('1\n999999999 1000000000 2\n') == 'OBEY\n'
    assert solve('1\n999999929 999999937 2\n') == 'REBEL\n'
    assert solve('1\n1000000000 999999999 30\n') == 'OBEY\n'
    assert solve('1\n99999971 99999989 2\n') == 'REBEL\n'
    assert solve('1\n100000039 100000049 2\n') == 'REBEL\n'
    assert solve('1\n38647284 772970073 21\n') == 'REBEL\n'
    assert solve('1\n234959823 469921219 3\n') == 'REBEL\n'
    assert solve('1\n99999999 100000001 2\n') == 'REBEL\n'
    assert solve('1\n999999999 999999997 2\n') == 'REBEL\n'
    assert solve('1\n99999 100001 2\n') == 'REBEL\n'
    assert solve('1\n1409 13337 1524200\n') == 'OBEY\n'
    assert solve('1\n7279424 3094044 1736295\n') == 'OBEY\n'
    assert solve('1\n4807078 8896259 2846398\n') == 'OBEY\n'
    assert solve('1\n804289384 846930887 681692778\n') == 'OBEY\n'
    assert solve('1\n9532069 5631144 8332312\n') == 'OBEY\n'
    assert solve('1\n852737558 154334374 81714164\n') == 'OBEY\n'
    assert solve('1\n999999999 1000000000 1000000000\n') == 'OBEY\n'
    assert solve('1\n1000000000 999999999 1000000000\n') == 'OBEY\n'
    print('OK')

if __name__ == '__main__':
    main()
