import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 14\n') == '19\n'
    assert solve('381 492\n') == '873\n'
    assert solve('536 298\n') == '834\n'
    assert solve('143 522\n') == '665\n'
    assert solve('433 126\n') == '559\n'
    assert solve('723 350\n') == '1073\n'
    assert solve('632 264\n') == '896\n'
    assert solve('923 488\n') == '1411\n'
    assert solve('522 92\n') == '614\n'
    assert solve('953 553\n') == '1506\n'
    assert solve('242 86\n') == '328\n'
    assert solve('151 691\n') == '842\n'
    assert solve('441 915\n') == '1356\n'
    assert solve('740 519\n') == '1259\n'
    assert solve('339 433\n') == '772\n'
    assert solve('629 657\n') == '1286\n'
    assert solve('538 261\n') == '799\n'
    assert solve('828 485\n') == '1313\n'
    assert solve('117 399\n') == '516\n'
    assert solve('399 280\n') == '679\n'
    print('OK')

if __name__ == '__main__':
    main()
