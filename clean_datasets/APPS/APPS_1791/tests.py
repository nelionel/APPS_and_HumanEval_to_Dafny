import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('ABRACADABRA\n') == '3\n'
    assert solve('ABBBCBDB\n') == '3\n'
    assert solve('AB\n') == '1\n'
    assert solve('ABBCDEFB\n') == '3\n'
    assert solve('THISISATEST\n') == '3\n'
    assert solve('Z\n') == '1\n'
    assert solve('ZZ\n') == '2\n'
    assert solve('ABCDEFGHIJKLMNOPQRSTUVWXYZ\n') == '1\n'
    assert solve('ABACBCABACACB\n') == '4\n'
    assert solve('LEHLLLLLLHAFGEGLLHAFDLHHLLLLLDGGEHGGHLLLLLLLLDFLCBLLEFLLCBLLCGLEDLGGLECLDGLEHLLLGELLLEGLLLLGDLLLDALD\n') == '49\n'
    assert solve('THISISTHELASTTEST\n') == '3\n'
    print('OK')

if __name__ == '__main__':
    main()
