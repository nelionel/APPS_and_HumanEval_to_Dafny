import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6 1\n') == '3\n'
    assert solve('6 2\n') == '875000008\n'
    assert solve('60 5\n') == '237178099\n'
    assert solve('2 4\n') == '562500005\n'
    assert solve('12 3\n') == '775462970\n'
    assert solve('55 5\n') == '789062507\n'
    assert solve('935 9\n') == '658825880\n'
    assert solve('1 10000\n') == '1\n'
    assert solve('120 1\n') == '500000026\n'
    assert solve('1000000000000000 10000\n') == '215514159\n'
    assert solve('671058194037157 8673\n') == '298638658\n'
    assert solve('900018062553298 4801\n') == '345432320\n'
    assert solve('128973636102142 5521\n') == '99152648\n'
    assert solve('999999999999993 8123\n') == '868053217\n'
    assert solve('260858031033600 9696\n') == '692221824\n'
    assert solve('562949953421312 9779\n') == '98057767\n'
    assert solve('357933504618282 1649\n') == '197730476\n'
    assert solve('586884783199831 5073\n') == '883678085\n'
    assert solve('187877211524483 8497\n') == '562808746\n'
    assert solve('866421317361600 10000\n') == '82212846\n'
    print('OK')

if __name__ == '__main__':
    main()
