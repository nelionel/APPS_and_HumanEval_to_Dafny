import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('127\n') == '4\n'
    assert solve('3\n') == '3\n'
    assert solve('44852\n') == '16\n'
    assert solve('43637\n') == '16\n'
    assert solve('99788\n') == '15\n'
    assert solve('35861\n') == '15\n'
    assert solve('59049\n') == '1\n'
    assert solve('46656\n') == '1\n'
    assert solve('1\n') == '1\n'
    assert solve('15\n') == '2\n'
    assert solve('6\n') == '1\n'
    assert solve('9\n') == '1\n'
    assert solve('486\n') == '5\n'
    assert solve('28277\n') == '9\n'
    assert solve('76641\n') == '7\n'
    assert solve('14248\n') == '9\n'
    assert solve('434\n') == '4\n'
    assert solve('5139\n') == '8\n'
    assert solve('100000\n') == '7\n'
    print('OK')

if __name__ == '__main__':
    main()
