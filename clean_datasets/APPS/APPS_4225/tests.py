import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 1 1 3\n') == '2\n'
    assert solve('1 2 3 4\n') == '0\n'
    assert solve('2000000000 0 0 2000000000\n') == '2000000000\n'
    assert solve('1000000000 500000000 500000000 1\n') == '1\n'
    assert solve('0 0 2000000000 2000000000\n') == '-2000000000\n'
    assert solve('1000000000 500000000 500000000 500000000\n') == '500000000\n'
    assert solve('0 0 2000000000 1000000000\n') == '-1000000000\n'
    assert solve('221058911 566965327 685099248 221058910\n') == '221058910\n'
    assert solve('419757406 928792497 651450097 419757406\n') == '419757406\n'
    assert solve('1000000000 199342280 739321284 1199342280\n') == '1000000000\n'
    assert solve('1000000000 199342280 739321284 1199342281\n') == '999999999\n'
    assert solve('206383196 349216559 1444400245 1999999999\n') == '-1238017048\n'
    assert solve('206383196 349216559 1444400245 2000000000\n') == '-1238017049\n'
    assert solve('0 0 1000000000 1\n') == '-1\n'
    assert solve('1000000000 0 1000000000 1000000001\n') == '999999999\n'
    print('OK')

if __name__ == '__main__':
    main()
