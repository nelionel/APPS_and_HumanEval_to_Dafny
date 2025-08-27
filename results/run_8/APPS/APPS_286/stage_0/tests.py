import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7\n') == '4\n'
    assert solve('8\n') == '5\n'
    assert solve('9\n') == '5\n'
    assert solve('1\n') == '1\n'
    assert solve('286\n') == '144\n'
    assert solve('48\n') == '25\n'
    assert solve('941\n') == '471\n'
    assert solve('45154\n') == '22578\n'
    assert solve('60324\n') == '30163\n'
    assert solve('91840\n') == '45921\n'
    assert solve('41909\n') == '20955\n'
    assert solve('58288\n') == '29145\n'
    assert solve('91641\n') == '45821\n'
    assert solve('62258\n') == '31130\n'
    assert solve('79811\n') == '39906\n'
    assert solve('88740\n') == '44371\n'
    assert solve('12351\n') == '6176\n'
    assert solve('1960\n') == '981\n'
    assert solve('29239\n') == '14620\n'
    assert solve('85801\n') == '42901\n'
    print('OK')

if __name__ == '__main__':
    main()
