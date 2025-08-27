import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 1000000007\n') == '2\n'
    assert solve('3 1000000009\n') == '118\n'
    assert solve('50 111111113\n') == '1456748\n'
    assert solve('3000 123456791\n') == '16369789\n'
    assert solve('4 841234127\n') == '58456\n'
    assert solve('5 631912433\n') == '498123872\n'
    assert solve('6 183839263\n') == '89233988\n'
    assert solve('7 967326497\n') == '890471828\n'
    assert solve('9 461901653\n') == '263465108\n'
    assert solve('12 747607109\n') == '688931492\n'
    assert solve('16 276468149\n') == '276438541\n'
    assert solve('22 632333839\n') == '47276516\n'
    assert solve('30 665143007\n') == '236834044\n'
    assert solve('40 584739203\n') == '215228481\n'
    assert solve('41 335626789\n') == '175945265\n'
    assert solve('42 465475597\n') == '430653028\n'
    assert solve('43 647685949\n') == '40411501\n'
    assert solve('44 991135273\n') == '427926787\n'
    assert solve('45 435994553\n') == '246856380\n'
    assert solve('46 725909941\n') == '135761019\n'
    print('OK')

if __name__ == '__main__':
    main()
