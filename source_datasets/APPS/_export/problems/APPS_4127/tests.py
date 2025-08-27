import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('198 1.10\n') == '217\n'
    assert solve('1 0.01\n') == '0\n'
    assert solve('1000000000000000 9.99\n') == '9990000000000000\n'
    assert solve('776013196293085 2.60\n') == '2017634310362021\n'
    assert solve('776013196293085 8.11\n') == '6293467021936919\n'
    assert solve('999990000000001 9.99\n') == '9989900100000009\n'
    assert solve('999990000000010 9.90\n') == '9899901000000099\n'
    assert solve('999990000000100 9.99\n') == '9989900100000999\n'
    assert solve('981260158257699 5.74\n') == '5632433308399192\n'
    assert solve('547116602434646 4.44\n') == '2429197714809828\n'
    assert solve('408917861643436 0.80\n') == '327134289314748\n'
    assert solve('842184971396729 3.24\n') == '2728679307325401\n'
    assert solve('664706138336385 9.79\n') == '6507473094313209\n'
    assert solve('755808190852409 4.65\n') == '3514508087463701\n'
    assert solve('901335694041665 3.32\n') == '2992434504218327\n'
    assert solve('586599810888828 0.09\n') == '52793982979994\n'
    assert solve('719260799964413 3.27\n') == '2351982815883630\n'
    assert solve('609041597884348 1.20\n') == '730849917461217\n'
    assert solve('816458265788623 1.96\n') == '1600258200945701\n'
    assert solve('814793613347395 1.99\n') == '1621439290561316\n'
    print('OK')

if __name__ == '__main__':
    main()
