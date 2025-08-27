import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('373\n') == 'Yes\n'
    assert solve('121\n') == 'No\n'
    assert solve('436\n') == 'Yes\n'
    assert solve('7\n') == 'Yes\n'
    assert solve('8\n') == 'No\n'
    assert solve('4357087936\n') == 'Yes\n'
    assert solve('806975480\n') == 'Yes\n'
    assert solve('3333333333\n') == 'Yes\n'
    assert solve('90785\n') == 'Yes\n'
    assert solve('7467467\n') == 'Yes\n'
    assert solve('64\n') == 'Yes\n'
    assert solve('584609\n') == 'Yes\n'
    assert solve('69154\n') == 'No\n'
    assert solve('363567\n') == 'No\n'
    assert solve('557654\n') == 'No\n'
    assert solve('772961\n') == 'No\n'
    assert solve('788958\n') == 'No\n'
    assert solve('992045\n') == 'No\n'
    assert solve('116325\n') == 'No\n'
    assert solve('320432\n') == 'No\n'
    print('OK')

if __name__ == '__main__':
    main()
