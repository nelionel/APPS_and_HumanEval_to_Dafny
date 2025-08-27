import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n') == '27\n'
    assert solve('1\n') == '4\n'
    assert solve('2\n') == '22\n'
    assert solve('4\n') == '58\n'
    assert solve('5\n') == '85\n'
    assert solve('6\n') == '94\n'
    assert solve('7\n') == '121\n'
    assert solve('8\n') == '166\n'
    assert solve('9\n') == '202\n'
    assert solve('10\n') == '265\n'
    assert solve('11\n') == '274\n'
    assert solve('12\n') == '319\n'
    assert solve('13\n') == '346\n'
    assert solve('14\n') == '355\n'
    assert solve('15\n') == '378\n'
    assert solve('16\n') == '382\n'
    assert solve('17\n') == '391\n'
    assert solve('18\n') == '438\n'
    assert solve('19\n') == '454\n'
    assert solve('20\n') == '483\n'
    print('OK')

if __name__ == '__main__':
    main()
