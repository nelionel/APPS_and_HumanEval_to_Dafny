import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1\n') == '1\n'
    assert solve('2\n') == '3\n'
    assert solve('3\n') == '9\n'
    assert solve('4\n') == '27\n'
    assert solve('5\n') == '84\n'
    assert solve('6\n') == '270\n'
    assert solve('7\n') == '892\n'
    assert solve('8\n') == '3012\n'
    assert solve('9\n') == '10350\n'
    assert solve('10\n') == '36074\n'
    assert solve('11\n') == '127218\n'
    assert solve('12\n') == '453096\n'
    assert solve('13\n') == '1627377\n'
    assert solve('14\n') == '5887659\n'
    assert solve('15\n') == '21436353\n'
    assert solve('450\n') == '690479399\n'
    assert solve('999\n') == '742390865\n'
    assert solve('1000\n') == '143886430\n'
    assert solve('16\n') == '78484401\n'
    assert solve('17\n') == '288779727\n'
    print('OK')

if __name__ == '__main__':
    main()
