import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 3 6 18\n') == '3'
    assert solve('4 6 20 201\n') == '15'
    assert solve('15 27 100 10000\n') == '74'
    assert solve('105 60 3456 78910\n') == '179'
    assert solve('1 1 1000 100000\n') == '99001'
    assert solve('3 2 5 5\n') == '0'
    assert solve('555 777 1 1000000\n') == '257'
    assert solve('1000 1000 1 32323\n') == '32'
    assert solve('45 125 93451125 100000000\n') == '5821'
    assert solve('101 171 1 1000000000\n') == '57900'
    assert solve('165 255 69696 1000000000\n') == '356482'
    assert solve('555 777 666013 1000000000\n') == '257229'
    assert solve('23 46 123321 900000000\n') == '19562537'
    assert solve('321 123 15 1000000\n') == '75'
    assert solve('819 1000 9532 152901000\n') == '186'
    assert solve('819 1000 10000 1000000\n') == '1'
    assert solve('1 1 1 1\n') == '1'
    assert solve('1 2 2 1000003\n') == '500001'
    assert solve('1 1 1 1000000000\n') == '1000000000'
    assert solve('10 15 69 195610342\n') == '6520342'
    print('OK')

if __name__ == '__main__':
    main()
