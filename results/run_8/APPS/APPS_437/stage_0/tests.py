import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1\n') == '1.000000000000\n'
    assert solve('2\n') == '1.500000000000\n'
    assert solve('100000\n') == '12.090146129863\n'
    assert solve('3\n') == '1.833333333333\n'
    assert solve('4\n') == '2.083333333333\n'
    assert solve('5\n') == '2.283333333333\n'
    assert solve('99999\n') == '12.090136129863\n'
    assert solve('6\n') == '2.450000000000\n'
    assert solve('7\n') == '2.592857142857\n'
    assert solve('8\n') == '2.717857142857\n'
    assert solve('9\n') == '2.828968253968\n'
    assert solve('10\n') == '2.928968253968\n'
    assert solve('11\n') == '3.019877344877\n'
    assert solve('12\n') == '3.103210678211\n'
    assert solve('13\n') == '3.180133755134\n'
    assert solve('14\n') == '3.251562326562\n'
    assert solve('15\n') == '3.318228993229\n'
    assert solve('16\n') == '3.380728993229\n'
    assert solve('17\n') == '3.439552522641\n'
    assert solve('18\n') == '3.495108078196\n'
    print('OK')

if __name__ == '__main__':
    main()
