import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('12\n') == '1\n'
    assert solve('5\n') == '0\n'
    assert solve('1000000000000000000\n') == '124999999999999995\n'
    assert solve('0\n') == '0\n'
    assert solve('1\n') == '0\n'
    assert solve('999999999999999999\n') == '0\n'
    assert solve('1000000007\n') == '0\n'
    assert solve('237590337949089028\n') == '29698792243636116\n'
    assert solve('999003990299500294\n') == '124875498787437525\n'
    assert solve('190734863281250\n') == '23841857910156\n'
    assert solve('2\n') == '0\n'
    assert solve('48\n') == '4\n'
    assert solve('190734863281248\n') == '23841857910136\n'
    assert solve('158691406252\n') == '19836425780\n'
    assert solve('7629394531264\n') == '953674316407\n'
    print('OK')

if __name__ == '__main__':
    main()
