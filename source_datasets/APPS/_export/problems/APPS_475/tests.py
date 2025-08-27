import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 3 0\n') == '3\n'
    assert solve('3 2 1\n') == '4\n'
    assert solve('3 3 2\n') == '12\n'
    assert solve('123 45 67\n') == '212505593\n'
    assert solve('1234 567 890\n') == '661457723\n'
    assert solve('2000 23 45\n') == '383618765\n'
    assert solve('50 2000 40\n') == '461299924\n'
    assert solve('2000 2 1999\n') == '2\n'
    assert solve('3 1 0\n') == '1\n'
    assert solve('3 1 1\n') == '0\n'
    assert solve('1 1 0\n') == '1\n'
    assert solve('1 534 0\n') == '534\n'
    assert solve('1926 817 0\n') == '817\n'
    assert solve('1999 233 1998\n') == '929315320\n'
    assert solve('1139 1252 348\n') == '933447185\n'
    assert solve('1859 96 1471\n') == '33410781\n'
    assert solve('1987 237 1286\n') == '609458581\n'
    assert solve('1411 1081 1082\n') == '238077838\n'
    assert solve('1539 1221 351\n') == '938987357\n'
    assert solve('259 770 5\n') == '711761505\n'
    print('OK')

if __name__ == '__main__':
    main()
