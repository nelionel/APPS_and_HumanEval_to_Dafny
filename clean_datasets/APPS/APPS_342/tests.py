import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 1 1\n') == '4\n'
    assert solve('2 1 2\n') == '7\n'
    assert solve('3 5 2\n') == '11\n'
    assert solve('2 2 1\n') == '6\n'
    assert solve('1000000000 1000000000 1000000000\n') == '4000000000\n'
    assert solve('3 1 3\n') == '9\n'
    assert solve('2 2 3\n') == '10\n'
    assert solve('1 1 4\n') == '10\n'
    assert solve('1 1 2\n') == '6\n'
    assert solve('1 2 1\n') == '5\n'
    assert solve('3 6 3\n') == '13\n'
    assert solve('5 5 4\n') == '18\n'
    assert solve('41764 97259 54586\n') == '192701\n'
    assert solve('3698483 6798912 18096063\n') == '43589093\n'
    assert solve('13350712 76770926 61331309\n') == '149364043\n'
    assert solve('6 1 6\n') == '15\n'
    assert solve('3 7 5\n') == '17\n'
    assert solve('8 4 5\n') == '19\n'
    assert solve('8 8 7\n') == '30\n'
    assert solve('3 9 1\n') == '9\n'
    print('OK')

if __name__ == '__main__':
    main()
