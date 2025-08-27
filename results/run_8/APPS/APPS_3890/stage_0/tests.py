import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 2\n') == '54\n'
    assert solve('7 4\n') == '1728\n'
    assert solve('8 5\n') == '16875\n'
    assert solve('8 1\n') == '823543\n'
    assert solve('10 7\n') == '3176523\n'
    assert solve('12 8\n') == '536870912\n'
    assert solve('50 2\n') == '628702797\n'
    assert solve('100 8\n') == '331030906\n'
    assert solve('1000 8\n') == '339760446\n'
    assert solve('999 7\n') == '490075342\n'
    assert solve('685 7\n') == '840866481\n'
    assert solve('975 8\n') == '531455228\n'
    assert solve('475 5\n') == '449471303\n'
    assert solve('227 6\n') == '407444135\n'
    assert solve('876 8\n') == '703293724\n'
    assert solve('1000 1\n') == '760074701\n'
    assert solve('1000 2\n') == '675678679\n'
    assert solve('1000 3\n') == '330155123\n'
    assert solve('1000 4\n') == '660270610\n'
    assert solve('1000 5\n') == '583047503\n'
    print('OK')

if __name__ == '__main__':
    main()
