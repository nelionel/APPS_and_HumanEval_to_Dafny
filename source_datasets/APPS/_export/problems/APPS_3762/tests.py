import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1\n') == '2\n'
    assert solve('2\n') == '3\n'
    assert solve('3\n') == '5\n'
    assert solve('4\n') == '6\n'
    assert solve('8\n') == '17\n'
    assert solve('5\n') == '8\n'
    assert solve('6\n') == '11\n'
    assert solve('10\n') == '22\n'
    assert solve('20\n') == '83\n'
    assert solve('1023\n') == '229755605\n'
    assert solve('536870911\n') == '136222239\n'
    assert solve('641009859\n') == '492036594\n'
    assert solve('524125987\n') == '44663610\n'
    assert solve('702209411\n') == '697980284\n'
    assert solve('585325539\n') == '47973104\n'
    assert solve('58376259\n') == '916879166\n'
    assert solve('941492387\n') == '637139138\n'
    assert solve('824608515\n') == '698027138\n'
    assert solve('2691939\n') == '639274223\n'
    assert solve('802030518\n') == '176494376\n'
    print('OK')

if __name__ == '__main__':
    main()
