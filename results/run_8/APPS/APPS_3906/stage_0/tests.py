import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 3\n') == '8\n'
    assert solve('1 2\n') == '4\n'
    assert solve('1 1\n') == '2\n'
    assert solve('2 1\n') == '4\n'
    assert solve('1 3\n') == '6\n'
    assert solve('3 1\n') == '6\n'
    assert solve('2 5\n') == '18\n'
    assert solve('3 6\n') == '30\n'
    assert solve('2 2\n') == '6\n'
    assert solve('1 100000\n') == '935236457\n'
    assert solve('100000 1\n') == '935236457\n'
    assert solve('91697 91697\n') == '999949469\n'
    assert solve('86821 24538\n') == '1000000005\n'
    assert solve('100000 100000\n') == '870472905\n'
    assert solve('99999 1\n') == '822870997\n'
    assert solve('1 99999\n') == '822870997\n'
    assert solve('1 99998\n') == '112365460\n'
    assert solve('99998 1\n') == '112365460\n'
    assert solve('1 88588\n') == '153641669\n'
    assert solve('68869 1\n') == '840775285\n'
    print('OK')

if __name__ == '__main__':
    main()
