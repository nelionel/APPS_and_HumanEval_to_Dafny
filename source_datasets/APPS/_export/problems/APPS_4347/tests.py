import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n') == '1\n'
    assert solve('4\n') == '3\n'
    assert solve('8\n') == '1260\n'
    assert solve('20\n') == '12164510040883200\n'
    assert solve('6\n') == '40\n'
    assert solve('10\n') == '72576\n'
    assert solve('12\n') == '6652800\n'
    assert solve('14\n') == '889574400\n'
    assert solve('18\n') == '39520825344000\n'
    assert solve('16\n') == '163459296000\n'
    print('OK')

if __name__ == '__main__':
    main()
