import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1\n') == '1'
    assert solve('2\n') == '2'
    assert solve('3\n') == '1'
    assert solve('4\n') == '2'
    assert solve('5\n') == '1'
    assert solve('1000000000000000000\n') == '2'
    assert solve('999999999999999999\n') == '1'
    assert solve('321392715309062180\n') == '2'
    assert solve('95451113283177888\n') == '2'
    assert solve('25496382240130775\n') == '1'
    print('OK')

if __name__ == '__main__':
    main()
