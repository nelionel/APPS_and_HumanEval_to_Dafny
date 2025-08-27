import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('ATCODER\n') == '3\n'
    assert solve('HATAGAYA\n') == '5\n'
    assert solve('SHINJUKU\n') == '0\n'
    assert solve('A\n') == '1\n'
    assert solve('Z\n') == '0\n'
    assert solve('TTTTTTTTTT\n') == '10\n'
    assert solve('BBBBBBBBBB\n') == '0\n'
    assert solve('CG\n') == '2\n'
    assert solve('ABC\n') == '1\n'
    assert solve('ABTTGTTTC\n') == '7\n'
    assert solve('GACGCTCCAV\n') == '9\n'
    assert solve('CTTAHTGACT\n') == '5\n'
    assert solve('TGMJCTTDAA\n') == '3\n'
    print('OK')

if __name__ == '__main__':
    main()
