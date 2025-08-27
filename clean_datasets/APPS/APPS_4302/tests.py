import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 3\n') == '9\n'
    assert solve('3 4\n') == '7\n'
    assert solve('6 6\n') == '12\n'
    assert solve('13 4\n') == '25\n'
    assert solve('15 13\n') == '29\n'
    assert solve('3 20\n') == '39\n'
    assert solve('14 16\n') == '31\n'
    assert solve('10 10\n') == '20\n'
    assert solve('15 14\n') == '29\n'
    assert solve('16 17\n') == '33\n'
    assert solve('3 3\n') == '6\n'
    assert solve('20 20\n') == '40\n'
    print('OK')

if __name__ == '__main__':
    main()
