import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 2\n') == '0\n'
    assert solve('1 7\n') == '5\n'
    assert solve('314 1592\n') == '496080\n'
    assert solve('1 1\n') == '1\n'
    assert solve('1 1000000000\n') == '999999998\n'
    assert solve('237891668 1\n') == '237891666\n'
    assert solve('17890722 23878637\n') == '427205972767200\n'
    assert solve('1000000000 1000000000\n') == '999999996000000004\n'
    assert solve('2 8\n') == '0\n'
    assert solve('198278012 119900227\n') == '23773578011552250\n'
    print('OK')

if __name__ == '__main__':
    main()
