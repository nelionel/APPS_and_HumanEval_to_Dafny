import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 1 1\n') == '2\n'
    assert solve('3 1 4\n') == '370000006\n'
    assert solve('1000 123456 654321\n') == '977760856\n'
    assert solve('305 337309 378395\n') == '174667130\n'
    assert solve('108 531040 908573\n') == '145579983\n'
    assert solve('575 39377 68346\n') == '899189133\n'
    assert solve('66 199449 266025\n') == '27912582\n'
    assert solve('781 817338 452871\n') == '711597307\n'
    assert solve('99 534023 117289\n') == '29694885\n'
    assert solve('156 78149 46740\n') == '114906561\n'
    assert solve('57 339480 774350\n') == '622654301\n'
    assert solve('270 967166 795005\n') == '530539317\n'
    assert solve('628 446579 365440\n') == '214808787\n'
    assert solve('97 119368 2062\n') == '2436614\n'
    assert solve('757 869978 224540\n') == '921904658\n'
    assert solve('892 777143 664073\n') == '527873013\n'
    assert solve('177 2501 570142\n') == '779148936\n'
    assert solve('908 879494 944888\n') == '114377456\n'
    assert solve('734 32585 49636\n') == '684730644\n'
    assert solve('38 592277 400426\n') == '499077928\n'
    print('OK')

if __name__ == '__main__':
    main()
