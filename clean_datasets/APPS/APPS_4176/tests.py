import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 3\n') == '6\n'
    assert solve('123 456\n') == '18696\n'
    assert solve('100000 99999\n') == '9999900000\n'
    assert solve('22 75\n') == '1650\n'
    assert solve('26 45\n') == '1170\n'
    assert solve('72 81\n') == '648\n'
    assert solve('90371 92227\n') == '8334646217\n'
    assert solve('59054 56588\n') == '1670873876\n'
    assert solve('51038 78188\n') == '1995279572\n'
    assert solve('62600 51157\n') == '3202428200\n'
    assert solve('60247 56373\n') == '3396304131\n'
    assert solve('62017 74633\n') == '4628514761\n'
    assert solve('45728 91456\n') == '91456\n'
    assert solve('58422 87633\n') == '175266\n'
    assert solve('66700 40020\n') == '200100\n'
    assert solve('1 22723\n') == '22723\n'
    assert solve('15863 1\n') == '15863\n'
    print('OK')

if __name__ == '__main__':
    main()
