import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('0 1 1 1 1 0\n') == 'Yes\n'
    assert solve('1 1 0 0 1000 1000\n') == 'No\n'
    assert solve('1 0 2 0 3 0\n') == 'No\n'
    assert solve('3 4 0 0 4 3\n') == 'Yes\n'
    assert solve('-1000000000 1 0 0 1000000000 1\n') == 'Yes\n'
    assert solve('49152 0 0 0 0 81920\n') == 'No\n'
    assert solve('1 -1 4 4 2 -3\n') == 'No\n'
    assert solve('-2 -2 1 4 -2 0\n') == 'No\n'
    assert solve('5 0 4 -2 0 1\n') == 'No\n'
    assert solve('-4 -3 2 -1 -3 4\n') == 'No\n'
    assert solve('-3 -3 5 2 3 -1\n') == 'No\n'
    assert solve('-1000000000 -1000000000 0 0 1000000000 999999999\n') == 'No\n'
    assert solve('-1000000000 -1000000000 0 0 1000000000 1000000000\n') == 'No\n'
    assert solve('-357531221 381512519 -761132895 -224448284 328888775 -237692564\n') == 'No\n'
    assert solve('264193194 -448876521 736684426 -633906160 -328597212 -47935734\n') == 'No\n'
    assert solve('419578772 -125025887 169314071 89851312 961404059 21419450\n') == 'No\n'
    assert solve('-607353321 -620687860 248029390 477864359 728255275 -264646027\n') == 'No\n'
    assert solve('299948862 -648908808 338174789 841279400 -850322448 350263551\n') == 'No\n'
    assert solve('48517753 416240699 7672672 272460100 -917845051 199790781\n') == 'No\n'
    assert solve('-947393823 -495674431 211535284 -877153626 -522763219 -778236665\n') == 'No\n'
    print('OK')

if __name__ == '__main__':
    main()
