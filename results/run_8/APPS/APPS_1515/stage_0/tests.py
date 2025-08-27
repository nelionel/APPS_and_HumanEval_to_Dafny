import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6 5\n') == '142857'
    assert solve('1 2\n') == 'Impossible\n'
    assert solve('6 4\n') == '102564'
    assert solve('11 1\n') == '11111111111'
    assert solve('42 5\n') == '102040816326530612244897959183673469387755'
    assert solve('36 5\n') == '142857142857142857142857142857142857'
    assert solve('56 3\n') == '10344827586206896551724137931034482758620689655172413793'
    assert solve('88 9\n') == '1011235955056179775280898876404494382022471910112359550561797752808988764044943820224719'
    assert solve('81 7\n') == 'Impossible\n'
    assert solve('100 1\n') == '1111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111'
    assert solve('58 6\n') == '1016949152542372881355932203389830508474576271186440677966'
    assert solve('337 6\n') == 'Impossible\n'
    assert solve('11389 6\n') == 'Impossible\n'
    assert solve('1000000 3\n') == 'Impossible\n'
    assert solve('2 7\n') == 'Impossible\n'
    assert solve('1 1\n') == '1'
    print('OK')

if __name__ == '__main__':
    main()
