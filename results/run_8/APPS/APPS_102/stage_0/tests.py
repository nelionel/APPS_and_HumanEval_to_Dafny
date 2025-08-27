import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\n') == 'six\n'
    assert solve('99\n') == 'ninety-nine\n'
    assert solve('20\n') == 'twenty\n'
    assert solve('10\n') == 'ten\n'
    assert solve('15\n') == 'fifteen\n'
    assert solve('27\n') == 'twenty-seven\n'
    assert solve('40\n') == 'forty\n'
    assert solve('63\n') == 'sixty-three\n'
    assert solve('0\n') == 'zero\n'
    assert solve('1\n') == 'one\n'
    assert solve('2\n') == 'two\n'
    assert solve('8\n') == 'eight\n'
    assert solve('9\n') == 'nine\n'
    assert solve('11\n') == 'eleven\n'
    assert solve('12\n') == 'twelve\n'
    assert solve('13\n') == 'thirteen\n'
    assert solve('14\n') == 'fourteen\n'
    assert solve('16\n') == 'sixteen\n'
    assert solve('17\n') == 'seventeen\n'
    assert solve('18\n') == 'eighteen\n'
    print('OK')

if __name__ == '__main__':
    main()
