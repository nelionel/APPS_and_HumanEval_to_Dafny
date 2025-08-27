import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\n') == '1\n'
    assert solve('20\n') == '4\n'
    assert solve('1\n') == '0\n'
    assert solve('2\n') == '0\n'
    assert solve('3\n') == '0\n'
    assert solve('4\n') == '0\n'
    assert solve('2000000000\n') == '499999999\n'
    assert solve('1924704072\n') == '481176017\n'
    assert solve('73740586\n') == '18435146\n'
    assert solve('1925088820\n') == '481272204\n'
    assert solve('593070992\n') == '148267747\n'
    assert solve('1925473570\n') == '481368392\n'
    assert solve('629490186\n') == '157372546\n'
    assert solve('1980649112\n') == '495162277\n'
    assert solve('36661322\n') == '9165330\n'
    assert solve('1943590793\n') == '0\n'
    assert solve('71207034\n') == '17801758\n'
    assert solve('1757577394\n') == '439394348\n'
    assert solve('168305294\n') == '42076323\n'
    assert solve('1934896224\n') == '483724055\n'
    print('OK')

if __name__ == '__main__':
    main()
