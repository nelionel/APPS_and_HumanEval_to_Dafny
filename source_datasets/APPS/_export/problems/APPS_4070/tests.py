import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('11\n') == '2\n'
    assert solve('14\n') == '0\n'
    assert solve('61441\n') == '2\n'
    assert solve('571576\n') == '10\n'
    assert solve('2128506\n') == '3\n'
    assert solve('0\n') == '1\n'
    assert solve('2000000000\n') == '4\n'
    assert solve('143165576\n') == '14\n'
    assert solve('1741\n') == '2\n'
    assert solve('1919020031\n') == '3\n'
    assert solve('1795248373\n') == '5\n'
    assert solve('1818960378\n') == '5\n'
    assert solve('1285316221\n') == '3\n'
    assert solve('1309028227\n') == '5\n'
    assert solve('1304312649\n') == '8\n'
    assert solve('1180540990\n') == '5\n'
    assert solve('1204252996\n') == '3\n'
    assert solve('1199537418\n') == '4\n'
    assert solve('1075765759\n') == '2\n'
    assert solve('724264821\n') == '5\n'
    print('OK')

if __name__ == '__main__':
    main()
