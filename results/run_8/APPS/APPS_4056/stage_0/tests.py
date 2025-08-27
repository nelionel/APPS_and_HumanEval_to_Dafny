import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n1 2 3 4 5\n') == '1\n'
    assert solve('6\n6 90 12 18 30 18\n') == '4\n'
    assert solve('2\n385945560000 385945560000\n') == '4200\n'
    assert solve('1\n771891120000\n') == '4800\n'
    assert solve('3\n167266859760 151104713760 58992373440\n') == '320\n'
    assert solve('1\n999999999989\n') == '2\n'
    assert solve('1\n10000047259\n') == '2\n'
    assert solve('1\n1000000007\n') == '2\n'
    assert solve('2\n1000000007 1000000007\n') == '2\n'
    assert solve('3\n2 6 9\n') == '1\n'
    assert solve('1\n100000000019\n') == '2\n'
    assert solve('1\n99999999977\n') == '2\n'
    assert solve('1\n22801763489\n') == '2\n'
    assert solve('4\n6 600000000000 100000000000 33333333333\n') == '1\n'
    assert solve('1\n1000000009\n') == '2\n'
    assert solve('1\n998244353\n') == '2\n'
    assert solve('3\n6 15 10\n') == '1\n'
    assert solve('3\n99999999977 99999999977 99999999977\n') == '2\n'
    assert solve('1\n2000000014\n') == '4\n'
    assert solve('1\n999966000289\n') == '3\n'
    print('OK')

if __name__ == '__main__':
    main()
