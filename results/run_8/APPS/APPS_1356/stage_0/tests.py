import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('xaxxxxa\n') == '3\n'
    assert solve('aaabaa\n') == '6\n'
    assert solve('aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\n') == '50\n'
    assert solve('ababababababababababababababababababababababababav\n') == '49\n'
    assert solve('abababababababababababababababababababababababava\n') == '49\n'
    assert solve('abababababababababababababababababababababababavv\n') == '47\n'
    assert solve('a\n') == '1\n'
    assert solve('ap\n') == '1\n'
    assert solve('dya\n') == '1\n'
    assert solve('qyax\n') == '1\n'
    assert solve('ahaos\n') == '3\n'
    assert solve('caidsucitzpblhucxnzcdupstfoourafborgyqwvaymdk\n') == '5\n'
    assert solve('wqufdkunalpjjmeolduzppvzabhytailycojjhnsykfhim\n') == '5\n'
    assert solve('qfggoxltgxqqirqazusxblbhhuajrjrsuojnwvdnzwymhjx\n') == '3\n'
    assert solve('kvujzkexnkqygxalmlpupghpqqsvqsabpbgrhmwixfroghpm\n') == '3\n'
    assert solve('ckhklxvduyregcmxabkrbcnxxjlgoaiikpbvuamdvrksefigx\n') == '5\n'
    assert solve('yqahbyyoxltryqdmvenemaqnbakglgqolxnaifnqtoclnnqiab\n') == '9\n'
    assert solve('ass\n') == '1\n'
    assert solve('xaxax\n') == '3\n'
    print('OK')

if __name__ == '__main__':
    main()
