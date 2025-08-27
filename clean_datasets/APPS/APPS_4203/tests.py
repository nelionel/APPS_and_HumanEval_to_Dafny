import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('AtCoder\n') == 'AC\n'
    assert solve('ACoder\n') == 'WA\n'
    assert solve('AcycliC\n') == 'WA\n'
    assert solve('AtCoCo\n') == 'WA\n'
    assert solve('Atcoder\n') == 'WA\n'
    assert solve('AaCa\n') == 'AC\n'
    assert solve('ApproaCh\n') == 'AC\n'
    assert solve('AcCepted\n') == 'AC\n'
    assert solve('AccccCcccc\n') == 'AC\n'
    assert solve('ACcepted\n') == 'WA\n'
    assert solve('abcarCagc\n') == 'WA\n'
    assert solve('ATCoder\n') == 'WA\n'
    assert solve('AmvlkweClF\n') == 'WA\n'
    assert solve('AcCCCCCCCc\n') == 'WA\n'
    assert solve('zzzzzzzzzz\n') == 'WA\n'
    assert solve('ButCoder\n') == 'WA\n'
    print('OK')

if __name__ == '__main__':
    main()
