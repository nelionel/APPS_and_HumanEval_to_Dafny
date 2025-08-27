import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('heavymetalisheavymetal\n') == '3'
    assert solve('heavymetalismetal\n') == '2'
    assert solve('trueheavymetalissotruewellitisalsosoheavythatyoucanalmostfeeltheweightofmetalonyou\n') == '3'
    assert solve('fpgzbvhheavymheheavyzmheavyavyebknkhheavyhsbqmmetheavyalmetalheavyyomtua\n') == '5'
    assert solve('metametaheavyetalalmetalavylkeoheavyhemetaleavycdk\n') == '3'
    assert solve('hg\n') == '0'
    print('OK')

if __name__ == '__main__':
    main()
