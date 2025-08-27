import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('100\n60\n70\n') == '40\n'
    assert solve('410\n55\n70\n') == '5\n'
    assert solve('600\n60\n70\n') == '0\n'
    assert solve('50\n60\n70\n') == '50\n'
    assert solve('420\n70\n65\n') == '0\n'
    assert solve('1750\n45\n50\n') == '0\n'
    assert solve('100000000\n31\n33\n') == '0\n'
    assert solve('99\n100\n100\n') == '99\n'
    assert solve('99999998\n60\n75\n') == '8\n'
    assert solve('90\n80\n89\n') == '10\n'
    assert solve('999\n66\n74\n') == '9\n'
    assert solve('420\n65\n70\n') == '5\n'
    assert solve('1000\n63\n70\n') == '20\n'
    assert solve('1000\n60\n80\n') == '0\n'
    assert solve('8642\n70\n90\n') == '2\n'
    assert solve('10000\n68\n78\n') == '2\n'
    assert solve('11750\n49\n50\n') == '0\n'
    assert solve('54321\n63\n70\n') == '1\n'
    assert solve('99998\n68\n78\n') == '0\n'
    assert solve('99999\n70\n75\n') == '4\n'
    print('OK')

if __name__ == '__main__':
    main()
