import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('AB\nXC\nXB\nAC\n') == 'YES\n'
    assert solve('AB\nXC\nAC\nBX\n') == 'NO\n'
    assert solve('XC\nBA\nCB\nAX\n') == 'NO\n'
    assert solve('AB\nXC\nAX\nCB\n') == 'YES\n'
    assert solve('CB\nAX\nXA\nBC\n') == 'YES\n'
    assert solve('BC\nXA\nBA\nXC\n') == 'NO\n'
    assert solve('CA\nXB\nBA\nCX\n') == 'NO\n'
    assert solve('CA\nXB\nAC\nBX\n') == 'NO\n'
    assert solve('CB\nAX\nCX\nAB\n') == 'YES\n'
    assert solve('AX\nCB\nBC\nXA\n') == 'YES\n'
    assert solve('CA\nXB\nBA\nXC\n') == 'NO\n'
    assert solve('CX\nAB\nAX\nCB\n') == 'NO\n'
    assert solve('AB\nXC\nAB\nCX\n') == 'YES\n'
    assert solve('XC\nBA\nXC\nAB\n') == 'NO\n'
    assert solve('BA\nXC\nAC\nXB\n') == 'YES\n'
    assert solve('AX\nBC\nAC\nBX\n') == 'YES\n'
    assert solve('XC\nBA\nCB\nXA\n') == 'NO\n'
    assert solve('CB\nAX\nXC\nBA\n') == 'NO\n'
    assert solve('AX\nCB\nBC\nAX\n') == 'YES\n'
    assert solve('AB\nXC\nBX\nAC\n') == 'YES\n'
    print('OK')

if __name__ == '__main__':
    main()
