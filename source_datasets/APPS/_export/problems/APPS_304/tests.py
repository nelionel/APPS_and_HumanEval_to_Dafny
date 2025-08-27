import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('97\n') == '2\n'
    assert solve('2028\n') == '13\n'
    assert solve('1\n') == '1\n'
    assert solve('10\n') == '1\n'
    assert solve('168\n') == '6\n'
    assert solve('999999\n') == '6\n'
    assert solve('987654320023456789\n') == '29340299842560\n'
    assert solve('1000000000000000000\n') == '18\n'
    assert solve('74774\n') == '28\n'
    assert solve('2\n') == '1\n'
    assert solve('3\n') == '1\n'
    assert solve('4\n') == '1\n'
    assert solve('5\n') == '1\n'
    assert solve('6\n') == '1\n'
    assert solve('7\n') == '1\n'
    assert solve('8\n') == '1\n'
    assert solve('9\n') == '1\n'
    assert solve('101010101\n') == '246\n'
    assert solve('1010101010\n') == '456\n'
    assert solve('707070707070707070\n') == '92368\n'
    print('OK')

if __name__ == '__main__':
    main()
