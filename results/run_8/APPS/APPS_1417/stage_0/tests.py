import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n') == '8\n'
    assert solve('10\n') == '19210869\n'
    assert solve('1000000\n') == '739718215\n'
    assert solve('1\n') == '1\n'
    assert solve('17\n') == '466150679\n'
    assert solve('3\n') == '141\n'
    assert solve('5\n') == '177560\n'
    assert solve('6\n') == '9307164\n'
    assert solve('7\n') == '622090000\n'
    assert solve('8\n') == '111008220\n'
    assert solve('9\n') == '462523094\n'
    assert solve('103\n') == '506663771\n'
    assert solve('11\n') == '85147825\n'
    assert solve('152\n') == '472559655\n'
    assert solve('987654\n') == '801594140\n'
    assert solve('123452\n') == '37092478\n'
    assert solve('78266\n') == '379770260\n'
    assert solve('4\n') == '4360\n'
    print('OK')

if __name__ == '__main__':
    main()
