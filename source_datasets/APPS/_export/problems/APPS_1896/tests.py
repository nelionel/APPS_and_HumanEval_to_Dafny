import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n') == '19'
    assert solve('0\n') == '1'
    assert solve('1\n') == '7'
    assert solve('3\n') == '37'
    assert solve('749431\n') == '1684942719577'
    assert solve('748629743\n') == '1681339478558627377'
    assert solve('945234000\n') == '2680401947103702001'
    assert solve('900000000\n') == '2430000002700000001'
    assert solve('999999999\n') == '2999999997000000001'
    assert solve('1000000000\n') == '3000000003000000001'
    print('OK')

if __name__ == '__main__':
    main()
