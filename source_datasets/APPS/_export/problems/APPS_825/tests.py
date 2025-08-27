import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('24\n') == '3\n'
    assert solve('1\n') == '0\n'
    assert solve('64\n') == '3\n'
    assert solve('1000000007\n') == '1\n'
    assert solve('997764507000\n') == '7\n'
    assert solve('1000000000000\n') == '8\n'
    assert solve('32\n') == '2\n'
    assert solve('128\n') == '3\n'
    assert solve('1024\n') == '4\n'
    assert solve('1048576\n') == '5\n'
    assert solve('268435456\n') == '7\n'
    assert solve('34359738368\n') == '7\n'
    assert solve('549755813888\n') == '8\n'
    assert solve('999999999989\n') == '1\n'
    assert solve('999999999961\n') == '1\n'
    assert solve('999999999959\n') == '1\n'
    assert solve('999999999937\n') == '1\n'
    assert solve('999999999899\n') == '1\n'
    assert solve('999999999877\n') == '1\n'
    assert solve('200560490130\n') == '11\n'
    print('OK')

if __name__ == '__main__':
    main()
