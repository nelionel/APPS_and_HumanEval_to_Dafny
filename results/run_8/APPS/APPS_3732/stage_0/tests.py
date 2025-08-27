import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 2 5\n') == '2\n'
    assert solve('-1 4 15\n') == '4\n'
    assert solve('0 -1 5\n') == '-1\n'
    assert solve('0 1 8\n') == '5\n'
    assert solve('-134 -345 -134\n') == '0\n'
    assert solve('-134 -345 -133\n') == '-1\n'
    assert solve('999999999 -1000000000 1000000000\n') == '3\n'
    assert solve('0 0 0\n') == '0\n'
    assert solve('0 0 1\n') == '-1\n'
    assert solve('-1000000000000000000 1 1000000000000000000\n') == '1000000000000000087\n'
    assert solve('-3 26 -1\n') == '0\n'
    assert solve('-25 4 -8\n') == '0\n'
    assert solve('12 30 -8\n') == '0\n'
    assert solve('-12 17 3\n') == '0\n'
    assert solve('4 -11 28\n') == '8\n'
    assert solve('38 174 957147453\n') == '33\n'
    assert solve('154 30 763391461\n') == '33\n'
    assert solve('3 193 648520002\n') == '32\n'
    assert solve('139 82 923851170\n') == '33\n'
    assert solve('171 185 534908267\n') == '31\n'
    print('OK')

if __name__ == '__main__':
    main()
