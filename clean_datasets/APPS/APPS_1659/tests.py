import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 7\n+ 5\n- 10\n- 20\n+ 40\n- 20\n') == '22 1\n'
    assert solve('5 17\n- 16\n- 2\n- 98\n+ 100\n- 98\n') == '3 2\n'
    assert solve('6 1000000000\n+ 1000000000\n+ 1000000000\n+ 1000000000\n+ 1000000000\n+ 1000000000\n+ 1000000000\n') == '7000000000 0\n'
    assert solve('5 12\n- 12\n+ 7\n- 6\n- 1\n+ 46\n') == '46 0\n'
    assert solve('11 1000\n- 100\n+ 100\n+ 100\n+ 100\n+ 100\n- 100\n- 100\n- 100\n- 100\n- 100\n- 100\n') == '700 0\n'
    assert solve('1 0\n- 526403222\n') == '0 1\n'
    assert solve('1 897986543\n- 371188251\n') == '526798292 0\n'
    assert solve('1 0\n+ 1\n') == '1 0\n'
    assert solve('1 0\n- 1\n') == '0 1\n'
    assert solve('1 10\n+ 10\n') == '20 0\n'
    assert solve('1 3\n- 5\n') == '3 1\n'
    assert solve('1 0\n- 5\n') == '0 1\n'
    assert solve('1 0\n+ 5\n') == '5 0\n'
    print('OK')

if __name__ == '__main__':
    main()
