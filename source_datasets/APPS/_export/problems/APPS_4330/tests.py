import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 16\n') == '9\n'
    assert solve('0 3\n') == 'IMPOSSIBLE\n'
    assert solve('998244353 99824435\n') == '549034394\n'
    assert solve('0 1\n') == 'IMPOSSIBLE\n'
    assert solve('999999999 1000000000\n') == 'IMPOSSIBLE\n'
    assert solve('581751055 56228615\n') == '318989835\n'
    assert solve('232334010 962483782\n') == '597408896\n'
    assert solve('274100628 29096111\n') == 'IMPOSSIBLE\n'
    assert solve('369673908 845644227\n') == 'IMPOSSIBLE\n'
    assert solve('467793935 691627457\n') == '579710696\n'
    assert solve('3833907 617067938\n') == 'IMPOSSIBLE\n'
    print('OK')

if __name__ == '__main__':
    main()
