import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('10\n1 2 3 4 5 6 7 8\n') == '10\n'
    assert solve('0\n0 0 0 0 0 0 0 0\n') == '0\n'
    assert solve('3\n0 4 1 0 0 9 8 3\n') == '3\n'
    assert solve('27\n0 0 0 0 0 5 0 0\n') == '24\n'
    assert solve('178\n731 0 0 0 0 0 0 0\n') == '178\n'
    assert solve('9890292762705840\n0 0 0 0 7807819738278974 0 0 0\n') == '9890292762705840\n'
    assert solve('11994176272990019\n0 6395394930893349 0 0 0 0 0 0\n') == '11994176272990018\n'
    assert solve('7517891175237043\n0 0 0 0 0 0 0 1985236500005094\n') == '7517891175237040\n'
    assert solve('0\n0 10 0 0 0 0 0 0\n') == '0\n'
    assert solve('16\n10 0 0 0 0 0 0 0\n') == '10\n'
    assert solve('0\n2 0 0 0 0 0 0 0\n') == '0\n'
    assert solve('25\n0 0 0 0 2 0 6 0\n') == '24\n'
    assert solve('774\n84 0 0 0 460 0 0 0\n') == '774\n'
    assert solve('1843961714300273\n1144009530854086 0 3048782373340161 0 0 0 0 0\n') == '1843961714300273\n'
    assert solve('39402932710920212\n0 0 0 7036655838029546 0 2597660979346835 0 0\n') == '39402932710920212\n'
    assert solve('11171191554286070\n2626501702108587 0 0 0 0 5566294923912459 0 0\n') == '11171191554286070\n'
    assert solve('63\n0 0 0 2 0 0 11 0\n') == '63\n'
    assert solve('46\n0 3 0 7 0 0 0 0\n') == '34\n'
    assert solve('0\n0 0 11 0 0 0 0 0\n') == '0\n'
    assert solve('37\n0 0 0 7 8 3 0 0\n') == '37\n'
    print('OK')

if __name__ == '__main__':
    main()
