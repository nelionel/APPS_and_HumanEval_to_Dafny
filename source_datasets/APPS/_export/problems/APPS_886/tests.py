import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('527\n') == '572\n'
    assert solve('4573\n') == '3574\n'
    assert solve('1357997531\n') == '-1\n'
    assert solve('444443\n') == '444434\n'
    assert solve('22227\n') == '72222\n'
    assert solve('24683\n') == '34682\n'
    assert solve('11\n') == '-1\n'
    assert solve('1435678543\n') == '1435678534\n'
    assert solve('4250769\n') == '9250764\n'
    assert solve('4052769\n') == '9052764\n'
    assert solve('5685341\n') == '5685314\n'
    assert solve('1111111111111111231\n') == '1111111111111111132\n'
    assert solve('333333332379\n') == '333333339372\n'
    assert solve('85\n') == '58\n'
    assert solve('7700016673\n') == '7730016670\n'
    assert solve('35451519805848712272404365322858764249299938505103\n') == '35451519835848712272404365322858764249299938505100\n'
    assert solve('4314752277691991627730686134692292422155753465948025897701703862445837045929984759093775762579123919\n') == '9314752277691991627730686134692292422155753465948025897701703862445837045929984759093775762579123914\n'
    assert solve('21\n') == '12\n'
    assert solve('101\n') == '110\n'
    assert solve('503147\n') == '573140\n'
    print('OK')

if __name__ == '__main__':
    main()
