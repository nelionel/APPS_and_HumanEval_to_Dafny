import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 3\n') == '12\n'
    assert solve('10 15\n') == '39\n'
    assert solve('1 100\n') == '928\n'
    assert solve('100 10000\n') == '188446\n'
    assert solve('213 221442\n') == '5645356\n'
    assert solve('1 1000000\n') == '28733372\n'
    assert solve('1000000 1000000\n') == '38\n'
    assert solve('222145 353252\n') == '3860750\n'
    assert solve('2 1000000\n') == '28733370\n'
    assert solve('1 999999\n') == '28733334\n'
    assert solve('192 200\n') == '122\n'
    print('OK')

if __name__ == '__main__':
    main()
