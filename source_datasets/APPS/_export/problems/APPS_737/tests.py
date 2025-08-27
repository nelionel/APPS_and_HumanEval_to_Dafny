import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n') == '8\n'
    assert solve('11\n') == '14\n'
    assert solve('22\n') == '20\n'
    assert solve('3\n') == '8\n'
    assert solve('1024\n') == '128\n'
    assert solve('101\n') == '42\n'
    assert solve('30\n') == '22\n'
    assert solve('1000000\n') == '4000\n'
    assert solve('1\n') == '4\n'
    assert solve('2\n') == '6\n'
    assert solve('5\n') == '10\n'
    assert solve('6\n') == '10\n'
    assert solve('7\n') == '12\n'
    assert solve('8\n') == '12\n'
    assert solve('9\n') == '12\n'
    assert solve('10\n') == '14\n'
    assert solve('999000\n') == '3998\n'
    assert solve('999001\n') == '4000\n'
    assert solve('999999\n') == '4000\n'
    assert solve('933206\n') == '3866\n'
    print('OK')

if __name__ == '__main__':
    main()
