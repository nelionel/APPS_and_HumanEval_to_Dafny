import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6 3\n') == 'Yes\n'
    assert solve('4 2\n') == 'No\n'
    assert solve('1000 1001\n') == 'Yes\n'
    assert solve('1000000000 999999999\n') == 'Yes\n'
    assert solve('81452244 81452247\n') == 'No\n'
    assert solve('188032448 86524683\n') == 'Yes\n'
    assert solve('365289629 223844571\n') == 'No\n'
    assert solve('247579518 361164458\n') == 'No\n'
    assert solve('424836699 793451637\n') == 'No\n'
    assert solve('602093880 930771525\n') == 'No\n'
    assert solve('779351061 773124120\n') == 'Yes\n'
    assert solve('661640950 836815080\n') == 'No\n'
    assert solve('543930839 974134967\n') == 'No\n'
    assert solve('16155311 406422145\n') == 'No\n'
    assert solve('81601559 445618240\n') == 'No\n'
    assert solve('963891449 582938127\n') == 'No\n'
    assert solve('141148629 351661795\n') == 'No\n'
    assert solve('318405810 783948974\n') == 'No\n'
    assert solve('495662991 921268861\n') == 'No\n'
    assert solve('1 0\n') == 'No\n'
    print('OK')

if __name__ == '__main__':
    main()
