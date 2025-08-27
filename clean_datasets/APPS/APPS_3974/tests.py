import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('+-+-+\n') == '1\n'
    assert solve('---\n') == '3\n'
    assert solve('-\n') == '1\n'
    assert solve('--\n') == '2\n'
    assert solve('---\n') == '3\n'
    assert solve('----\n') == '4\n'
    assert solve('---+\n') == '3\n'
    assert solve('--+-\n') == '2\n'
    assert solve('--++\n') == '2\n'
    assert solve('-+--\n') == '2\n'
    assert solve('-++\n') == '2\n'
    assert solve('-++-\n') == '2\n'
    assert solve('+\n') == '1\n'
    assert solve('+-\n') == '1\n'
    assert solve('+--\n') == '2\n'
    assert solve('+--+\n') == '2\n'
    assert solve('++--\n') == '2\n'
    assert solve('-+++--+-++--+-+--+-+\n') == '3\n'
    assert solve('++-++--+++++-+++++---+++-++-++-\n') == '12\n'
    assert solve('----+-+--++---++---++-+-----+--\n') == '11\n'
    print('OK')

if __name__ == '__main__':
    main()
