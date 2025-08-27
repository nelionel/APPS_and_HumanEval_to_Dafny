import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('9 5\n') == '4\n'
    assert solve('3 3\n') == '2\n'
    assert solve('5 2\n') == '0\n'
    assert solve('6 0\n') == '1\n'
    assert solve('549755813887 549755813887\n') == '549755813886\n'
    assert solve('2 0\n') == '1\n'
    assert solve('2 2\n') == '0\n'
    assert solve('433864631347 597596794426\n') == '0\n'
    assert solve('80 12\n') == '4\n'
    assert solve('549755813888 549755813886\n') == '274877906944\n'
    assert solve('643057379466 24429729346\n') == '2048\n'
    assert solve('735465350041 356516240229\n') == '32768\n'
    assert solve('608032203317 318063018433\n') == '4096\n'
    assert solve('185407964720 148793115916\n') == '16384\n'
    assert solve('322414792152 285840263184\n') == '4096\n'
    assert solve('547616456703 547599679487\n') == '68719476736\n'
    assert solve('274861129991 274861129463\n') == '34359738368\n'
    assert solve('549688705887 549688703839\n') == '34359738368\n'
    assert solve('412182675455 412182609919\n') == '68719476736\n'
    assert solve('552972910589 546530328573\n') == '17179869184\n'
    print('OK')

if __name__ == '__main__':
    main()
