import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 2\n') == '3\n'
    assert solve('5 4\n') == '25\n'
    assert solve('7 2\n') == '49\n'
    assert solve('7 6\n') == '343\n'
    assert solve('10007 25\n') == '100140049\n'
    assert solve('40037 4\n') == '602961362\n'
    assert solve('5 0\n') == '625\n'
    assert solve('5 3\n') == '5\n'
    assert solve('7 1\n') == '823543\n'
    assert solve('13 5\n') == '2197\n'
    assert solve('13 4\n') == '169\n'
    assert solve('5 2\n') == '5\n'
    assert solve('11 1\n') == '311668616\n'
    assert solve('11 10\n') == '161051\n'
    assert solve('6907 2590\n') == '543643888\n'
    assert solve('3229 153\n') == '552691282\n'
    assert solve('727 282\n') == '471521101\n'
    assert solve('7621 6195\n') == '501036626\n'
    assert solve('4649 4648\n') == '460009811\n'
    assert solve('5527 1711\n') == '837297007\n'
    print('OK')

if __name__ == '__main__':
    main()
