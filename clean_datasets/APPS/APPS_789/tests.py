import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n') == '1\n'
    assert solve('7\n') == '2\n'
    assert solve('77\n') == '6\n'
    assert solve('4\n') == '1\n'
    assert solve('474744\n') == '83\n'
    assert solve('777774\n') == '125\n'
    assert solve('447\n') == '8\n'
    assert solve('774\n') == '13\n'
    assert solve('4\n') == '1\n'
    assert solve('4447747\n') == '140\n'
    assert solve('7747474\n') == '233\n'
    assert solve('4444\n') == '15\n'
    assert solve('4447\n') == '16\n'
    assert solve('7\n') == '2\n'
    assert solve('4\n') == '1\n'
    assert solve('4447744\n') == '139\n'
    assert solve('77474\n') == '57\n'
    assert solve('7747\n') == '28\n'
    assert solve('444\n') == '7\n'
    assert solve('7\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
