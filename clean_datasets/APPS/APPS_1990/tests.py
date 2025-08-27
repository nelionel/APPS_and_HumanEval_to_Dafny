import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('11\n(RaRbR)L)L(\n') == '-1 -1 -1 -1 -1 -1 1 1 -1 -1 2 '
    assert solve('11\n(R)R(R)Ra)c\n') == '-1 -1 1 1 -1 -1 1 1 1 -1 1 '
    assert solve('1\na\n') == '0 '
    assert solve('3\n(R)\n') == '-1 -1 1 '
    assert solve('3\n(R(\n') == '-1 -1 -1 '
    assert solve('3\n)R)\n') == '-1 -1 -1 '
    assert solve('3\n)R(\n') == '-1 -1 -1 '
    assert solve('3\n(l)\n') == '-1 0 -1 '
    assert solve('21\n(RRRRR)LLLL(RRR)LL(R)\n') == '-1 -1 -1 -1 -1 -1 1 1 1 1 1 -1 -1 -1 -1 2 2 2 -1 -1 3 '
    print('OK')

if __name__ == '__main__':
    main()
