import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 10\n') == '7\n'
    assert solve('100 200\n') == '5\n'
    assert solve('1 2000000000\n') == '326\n'
    assert solve('1088391168 1934917632\n') == '17\n'
    assert solve('1088391167 1934917632\n') == '17\n'
    assert solve('1088391169 1934917632\n') == '16\n'
    assert solve('1088391168 1934917631\n') == '16\n'
    assert solve('1088391168 1934917633\n') == '17\n'
    assert solve('4 134217728\n') == '250\n'
    assert solve('209952 43046722\n') == '112\n'
    assert solve('25165825 43046719\n') == '13\n'
    assert solve('5183 25165825\n') == '153\n'
    assert solve('388645 455910\n') == '3\n'
    assert solve('472069 972050\n') == '14\n'
    assert solve('1 1\n') == '1\n'
    assert solve('2 2\n') == '1\n'
    assert solve('12 1999999931\n') == '319\n'
    assert solve('1999999999 1999999999\n') == '0\n'
    assert solve('2000000000 2000000000\n') == '0\n'
    assert solve('1934917632 1934917632\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
