import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('10\nGGGSGGGSGG\n') == '7\n'
    assert solve('4\nGGGG\n') == '4\n'
    assert solve('3\nSSS\n') == '0\n'
    assert solve('11\nSGGGGSGGGGS\n') == '8\n'
    assert solve('300\nSSGSGSSSGSGSSSSGGSGSSGGSGSGGSSSGSSGSGGSSGGSGSSGGSGGSSGSSSGSGSGSSGSGGSSSGSSGSSGGGGSSGSSGSSGSGGSSSSGGGGSSGSSSSSSSSGSSSSGSGSSSSSSSSGSGSSSSGSSGGSSGSGSSSSSSGSGSSSGGSSGSGSSGSSSSSSGGGSSSGSGSGSGGSGGGSSGSGSSSGSSGGSSGSSGGGGSGSSGSSSSGGSSSSGGSGSSSSSSGSSSGGGSGSGGSSGSSSSSSGGSSSGSSSSGGGSSGSSSGSGGGSSSSGSSSGSGSGGGGS\n') == '6\n'
    assert solve('2\nSS\n') == '0\n'
    assert solve('2\nSG\n') == '1\n'
    assert solve('2\nGS\n') == '1\n'
    assert solve('2\nGG\n') == '2\n'
    assert solve('6\nGGSSGG\n') == '3\n'
    assert solve('5\nGGSSG\n') == '3\n'
    assert solve('11\nSGGGGGSSSSG\n') == '6\n'
    assert solve('7\nGGGSSSG\n') == '4\n'
    assert solve('15\nGGSSGGGGGGGSSGG\n') == '8\n'
    assert solve('6\nGSSSGG\n') == '3\n'
    assert solve('4\nGSSG\n') == '2\n'
    assert solve('10\nGSSGGGGSSG\n') == '5\n'
    assert solve('8\nGSSSGGGG\n') == '5\n'
    assert solve('8\nSGGSGGGG\n') == '6\n'
    assert solve('12\nGGGSSGGGGSSG\n') == '5\n'
    print('OK')

if __name__ == '__main__':
    main()
