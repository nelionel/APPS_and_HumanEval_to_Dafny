import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('8 13\n') == '2\n'
    assert solve('54 65\n') == '1\n'
    assert solve('1 4\n') == '2\n'
    assert solve('10 17\n') == '11\n'
    assert solve('290178 291177\n') == '208323\n'
    assert solve('336594 337545\n') == '115131\n'
    assert solve('61024 61453\n') == '30782\n'
    assert solve('82747 83560\n') == '247331\n'
    assert solve('124075 124692\n') == '65961\n'
    assert solve('1 1000\n') == '498500\n'
    assert solve('130815 131327\n') == '1\n'
    assert solve('498500 499499\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
