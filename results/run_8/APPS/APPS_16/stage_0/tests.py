import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1\n4\n3\n') == '1\n'
    assert solve('0\n0\n0\n0\n') == '1\n'
    assert solve('1\n2\n3\n4\n') == '0\n'
    assert solve('1000000000\n1000000000\n1000000000\n1000000000\n') == '1\n'
    assert solve('1000000000\n1000000000\n1000000000\n999999999\n') == '0\n'
    assert solve('1000000000\n999999999\n1000000000\n1000000000\n') == '1\n'
    assert solve('0\n1000000000\n0\n0\n') == '1\n'
    assert solve('0\n0\n1\n0\n') == '0\n'
    assert solve('4\n3\n2\n1\n') == '0\n'
    assert solve('1\n2\n2\n1\n') == '1\n'
    assert solve('2\n0\n2\n0\n') == '0\n'
    assert solve('1\n0\n1\n1\n') == '1\n'
    assert solve('20123\n1\n1\n1\n') == '0\n'
    assert solve('0\n40\n2\n0\n') == '0\n'
    assert solve('925\n22\n24\n111\n') == '0\n'
    assert solve('1\n20\n20\n1\n') == '1\n'
    assert solve('0\n1\n1\n0\n') == '0\n'
    assert solve('1\n1\n0\n1\n') == '1\n'
    assert solve('20123\n2\n3\n4\n') == '0\n'
    assert solve('0\n0\n0\n1\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
