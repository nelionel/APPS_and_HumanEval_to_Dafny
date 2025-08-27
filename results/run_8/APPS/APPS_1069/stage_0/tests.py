import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n') == '4\n'
    assert solve('124356983594583453458888889\n') == '0\n'
    assert solve('2\n') == '0\n'
    assert solve('7854\n') == '0\n'
    assert solve('584660\n') == '4\n'
    assert solve('464\n') == '4\n'
    assert solve('192329\n') == '0\n'
    assert solve('85447\n') == '0\n'
    assert solve('956\n') == '4\n'
    assert solve('83\n') == '0\n'
    assert solve('33\n') == '0\n'
    assert solve('64\n') == '4\n'
    assert solve('971836\n') == '4\n'
    assert solve('578487\n') == '0\n'
    assert solve('71752\n') == '4\n'
    assert solve('2563\n') == '0\n'
    assert solve('51494\n') == '0\n'
    assert solve('247\n') == '0\n'
    assert solve('52577\n') == '0\n'
    assert solve('13\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
