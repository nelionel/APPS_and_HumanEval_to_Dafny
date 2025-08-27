import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 2\n') == '9\n'
    assert solve('3 200\n') == '10813692\n'
    assert solve('100000 100000\n') == '742202979\n'
    assert solve('2 1000\n') == '4449880\n'
    assert solve('2 100000\n') == '434344400\n'
    assert solve('2 1\n') == '1\n'
    assert solve('100000 1\n') == '1\n'
    assert solve('100000 2\n') == '607723521\n'
    assert solve('99991 99989\n') == '215961669\n'
    assert solve('36 99291\n') == '172687341\n'
    assert solve('37 99737\n') == '970603294\n'
    assert solve('59 64993\n') == '18262776\n'
    assert solve('26 92227\n') == '918730256\n'
    assert solve('8 56588\n') == '72458729\n'
    assert solve('7775 25\n') == '730604182\n'
    assert solve('63982 84\n') == '197281944\n'
    assert solve('68417 56\n') == '846122547\n'
    assert solve('31932 2\n') == '765164197\n'
    assert solve('95728 37\n') == '20491686\n'
    assert solve('23857 50338\n') == '123598436\n'
    print('OK')

if __name__ == '__main__':
    main()
