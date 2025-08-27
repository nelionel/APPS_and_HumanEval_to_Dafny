import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n') == '16'
    assert solve('583291\n') == '135712853'
    assert solve('3\n') == '2'
    assert solve('1000000\n') == '23581336'
    assert solve('66\n') == '257415584'
    assert solve('33\n') == '762187807'
    assert solve('336161\n') == '234634596'
    assert solve('885131\n') == '329995454'
    assert solve('482331\n') == '722928541'
    assert solve('79531\n') == '162141608'
    assert solve('652615\n') == '960319213'
    assert solve('768208\n') == '635322133'
    print('OK')

if __name__ == '__main__':
    main()
