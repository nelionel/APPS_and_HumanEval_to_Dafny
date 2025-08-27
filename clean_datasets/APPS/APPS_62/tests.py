import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n1 1\n') == 'BitLGM\n'
    assert solve('2\n1 2\n') == 'BitAryo\n'
    assert solve('3\n1 2 1\n') == 'BitLGM\n'
    assert solve('2\n1 3\n') == 'BitLGM\n'
    assert solve('2\n3 5\n') == 'BitAryo\n'
    assert solve('2\n9 10\n') == 'BitLGM\n'
    assert solve('2\n6 8\n') == 'BitLGM\n'
    assert solve('3\n0 0 0\n') == 'BitAryo\n'
    assert solve('2\n223 58\n') == 'BitLGM\n'
    assert solve('2\n106 227\n') == 'BitLGM\n'
    assert solve('2\n125 123\n') == 'BitLGM\n'
    assert solve('3\n31 132 7\n') == 'BitLGM\n'
    assert solve('2\n41 29\n') == 'BitLGM\n'
    assert solve('3\n103 286 100\n') == 'BitLGM\n'
    assert solve('3\n9 183 275\n') == 'BitLGM\n'
    assert solve('3\n19 88 202\n') == 'BitLGM\n'
    assert solve('3\n234 44 69\n') == 'BitLGM\n'
    assert solve('3\n244 241 295\n') == 'BitLGM\n'
    assert solve('1\n6\n') == 'BitLGM\n'
    assert solve('1\n231\n') == 'BitLGM\n'
    print('OK')

if __name__ == '__main__':
    main()
