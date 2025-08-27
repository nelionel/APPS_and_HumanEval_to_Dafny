import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 2\n') == '3\n'
    assert solve('6 8\n') == '3\n'
    assert solve('20 4\n') == '7\n'
    assert solve('1000000000000000000 1000000000000000000\n') == '1414213562\n'
    assert solve('1 1\n') == '1\n'
    assert solve('1 1000000000000000000\n') == '1\n'
    assert solve('1000000000000000000 1\n') == '1999999999\n'
    assert solve('1036191544337895 45523434\n') == '45523434\n'
    assert solve('1036191544337896 45523434\n') == '45523435\n'
    assert solve('1036191544337895 45523433\n') == '45523435\n'
    assert solve('1036191544337895 1\n') == '64379858\n'
    assert solve('1036191544337895 1000000000000000000\n') == '45523434\n'
    assert solve('30 3\n') == '9\n'
    assert solve('30 4\n') == '8\n'
    assert solve('6 100\n') == '3\n'
    assert solve('7 100\n') == '4\n'
    assert solve('1000000000000000000 99999999999\n') == '1414213562\n'
    assert solve('999999997351043581 1000000000000000000\n') == '1414213561\n'
    assert solve('911343366122896086 1416605974\n') == '1350069158\n'
    assert solve('828974163639871882 2010864527\n') == '1287613423\n'
    print('OK')

if __name__ == '__main__':
    main()
