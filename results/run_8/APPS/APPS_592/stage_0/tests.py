import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n') == '8'
    assert solve('6\n') == '28'
    assert solve('2\n') == '0'
    assert solve('1000\n') == '1286328'
    assert solve('100000\n') == '12898363344'
    assert solve('100\n') == '12600'
    assert solve('300\n') == '115440'
    assert solve('10\n') == '92'
    assert solve('20\n') == '440'
    assert solve('3\n') == '0'
    assert solve('5\n') == '8'
    assert solve('7\n') == '28'
    assert solve('8\n') == '52'
    assert solve('9\n') == '64'
    assert solve('39004\n') == '1962150044'
    assert solve('22308\n') == '641839188'
    assert solve('16054\n') == '332342852'
    assert solve('92775\n') == '11101694484'
    assert solve('5071\n') == '33141852'
    assert solve('53213\n') == '3652070664'
    print('OK')

if __name__ == '__main__':
    main()
