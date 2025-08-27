import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n') == '1\n'
    assert solve('12\n') == '3\n'
    assert solve('999999\n') == '200000\n'
    assert solve('41\n') == '9\n'
    assert solve('1000000\n') == '200000\n'
    assert solve('1\n') == '1\n'
    assert solve('2\n') == '1\n'
    assert solve('3\n') == '1\n'
    assert solve('4\n') == '1\n'
    assert solve('534204\n') == '106841\n'
    assert solve('469569\n') == '93914\n'
    assert solve('502877\n') == '100576\n'
    assert solve('942212\n') == '188443\n'
    assert solve('97\n') == '20\n'
    assert solve('53\n') == '11\n'
    assert solve('89\n') == '18\n'
    assert solve('574\n') == '115\n'
    assert solve('716\n') == '144\n'
    assert solve('729\n') == '146\n'
    assert solve('8901\n') == '1781\n'
    print('OK')

if __name__ == '__main__':
    main()
