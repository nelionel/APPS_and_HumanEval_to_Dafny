import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 2\n') == '4\n'
    assert solve('7 6\n') == '6\n'
    assert solve('10 3\n') == '30\n'
    assert solve('12 89\n') == '11\n'
    assert solve('32 15\n') == '167\n'
    assert solve('77 1\n') == '2926\n'
    assert solve('2 56\n') == '1\n'
    assert solve('100 100\n') == '99\n'
    assert solve('91 14\n') == '3016\n'
    assert solve('92 84\n') == '119\n'
    assert solve('42 41\n') == '41\n'
    assert solve('20 1\n') == '190\n'
    assert solve('50 1\n') == '1225\n'
    assert solve('20 79\n') == '19\n'
    assert solve('56 13\n') == '958\n'
    assert solve('84 15\n') == '2429\n'
    assert solve('7 100\n') == '6\n'
    assert solve('99 97\n') == '99\n'
    assert solve('97 99\n') == '96\n'
    assert solve('99 98\n') == '98\n'
    print('OK')

if __name__ == '__main__':
    main()
