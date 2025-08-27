import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1\n') == '4\n'
    assert solve('2\n') == '10\n'
    assert solve('10\n') == '244\n'
    assert solve('1000\n') == '48753\n'
    assert solve('2000\n') == '97753\n'
    assert solve('5000\n') == '244753\n'
    assert solve('10000\n') == '489753\n'
    assert solve('111199\n') == '5448504\n'
    assert solve('101232812\n') == '4960407541\n'
    assert solve('1000000000\n') == '48999999753\n'
    assert solve('3\n') == '20\n'
    assert solve('4\n') == '35\n'
    assert solve('5\n') == '56\n'
    assert solve('6\n') == '83\n'
    assert solve('7\n') == '116\n'
    assert solve('8\n') == '155\n'
    assert solve('9\n') == '198\n'
    assert solve('11\n') == '292\n'
    assert solve('12\n') == '341\n'
    assert solve('13\n') == '390\n'
    print('OK')

if __name__ == '__main__':
    main()
