import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7 2 5\n') == '4\n'
    assert solve('10 3 10\n') == '5\n'
    assert solve('56 18 40\n') == '20\n'
    assert solve('203 40 124\n') == '67\n'
    assert solve('903316762502 354723010040 354723105411\n') == '78355\n'
    assert solve('33534354842198 32529564319236 32529564342569\n') == '22239\n'
    assert solve('62518534961045 50734311240112 50734311287877\n') == '42439\n'
    assert solve('95173251245550 106288351347530 106288351372022\n') == '16565\n'
    assert solve('542 321 956\n') == '336\n'
    assert solve('3621 237 2637\n') == '2124\n'
    assert solve('9056 336 896\n') == '311\n'
    assert solve('36007 368 24490\n') == '13253\n'
    assert solve('244269 149154 244246\n') == '88609\n'
    assert solve('880234 669493 757150\n') == '73585\n'
    assert solve('3740160 1031384 1104236\n') == '64965\n'
    assert solve('11586121 15337246 15397874\n') == '41868\n'
    assert solve('38658997 35923164 35985664\n') == '36004\n'
    assert solve('192308932 207804787 207866400\n') == '44142\n'
    assert solve('950099012 175922161 176000556\n') == '69369\n'
    assert solve('2787326787 3799676481 3799680514\n') == '2618\n'
    print('OK')

if __name__ == '__main__':
    main()
