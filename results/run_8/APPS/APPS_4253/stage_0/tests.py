import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n') == '48\n'
    assert solve('15\n') == '675\n'
    assert solve('80\n') == '19200\n'
    assert solve('1\n') == '3\n'
    assert solve('2\n') == '12\n'
    assert solve('9\n') == '243\n'
    assert solve('10\n') == '300\n'
    assert solve('53\n') == '8427\n'
    assert solve('66\n') == '13068\n'
    assert solve('93\n') == '25947\n'
    assert solve('98\n') == '28812\n'
    assert solve('99\n') == '29403\n'
    assert solve('100\n') == '30000\n'
    print('OK')

if __name__ == '__main__':
    main()
