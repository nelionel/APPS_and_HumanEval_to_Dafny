import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('8 1 1\n') == '4\n'
    assert solve('8 1 10\n') == '8\n'
    assert solve('10 62 99\n') == '384\n'
    assert solve('88 417 591\n') == '4623\n'
    assert solve('57 5289 8444\n') == '60221\n'
    assert solve('382 81437847 324871127\n') == '2519291691\n'
    assert solve('244 575154303 436759189\n') == '5219536421\n'
    assert solve('85 902510038 553915152\n') == '6933531064\n'
    assert solve('1926 84641582 820814219\n') == '7184606427\n'
    assert solve('3768 561740421 232937477\n') == '5042211408\n'
    assert solve('2313 184063453 204869248\n') == '2969009745\n'
    assert solve('35896 278270961 253614967\n') == '5195579310\n'
    assert solve('483867 138842067 556741142\n') == '10712805143\n'
    assert solve('4528217 187553422 956731625\n') == '21178755627\n'
    assert solve('10000000 1000000000 1\n') == '8000000023\n'
    assert solve('10000000 1 100\n') == '1757\n'
    assert solve('10000000 1 1000000000\n') == '10000000\n'
    assert solve('10000000 1 1000\n') == '14224\n'
    assert solve('10000000 1 10\n') == '214\n'
    assert solve('1 1 1\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
