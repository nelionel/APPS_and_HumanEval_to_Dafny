import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('++-+-\n+-+-+\n') == '1.000000000000\n'
    assert solve('+-+-\n+-??\n') == '0.500000000000\n'
    assert solve('+++\n??-\n') == '0.000000000000\n'
    assert solve('++++++++++\n+++??++?++\n') == '0.125000000000\n'
    assert solve('--+++---+-\n??????????\n') == '0.205078125000\n'
    assert solve('+--+++--+-\n??????????\n') == '0.246093750000\n'
    assert solve('+\n+\n') == '1.000000000000\n'
    assert solve('-\n?\n') == '0.500000000000\n'
    assert solve('+\n-\n') == '0.000000000000\n'
    assert solve('-\n-\n') == '1.000000000000\n'
    assert solve('-\n+\n') == '0.000000000000\n'
    assert solve('+\n?\n') == '0.500000000000\n'
    assert solve('++++++++++\n++++++++++\n') == '1.000000000000\n'
    assert solve('++++++++++\n++++-+++++\n') == '0.000000000000\n'
    assert solve('----------\n++++++++++\n') == '0.000000000000\n'
    assert solve('++++++++++\n++++??++++\n') == '0.250000000000\n'
    assert solve('----------\n+++?++++-+\n') == '0.000000000000\n'
    assert solve('++++++++++\n++++++++?+\n') == '0.500000000000\n'
    assert solve('--++++--+\n?-+?-??+-\n') == '0.250000000000\n'
    assert solve('----------\n??????????\n') == '0.000976562500\n'
    print('OK')

if __name__ == '__main__':
    main()
