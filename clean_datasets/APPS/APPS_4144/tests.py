import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n') == '2\n'
    assert solve('1\n') == '0\n'
    assert solve('869121\n') == '2511445\n'
    assert solve('1000000\n') == '787616419\n'
    assert solve('3\n') == '54\n'
    assert solve('4\n') == '974\n'
    assert solve('5\n') == '14670\n'
    assert solve('6\n') == '199262\n'
    assert solve('7\n') == '2531214\n'
    assert solve('8\n') == '30683774\n'
    assert solve('9\n') == '359376750\n'
    assert solve('260522\n') == '765255076\n'
    assert solve('914575\n') == '875983450\n'
    assert solve('436426\n') == '851976198\n'
    assert solve('979445\n') == '664003445\n'
    assert solve('648772\n') == '256544986\n'
    assert solve('690081\n') == '725239657\n'
    assert solve('933447\n') == '664926777\n'
    assert solve('190629\n') == '995904938\n'
    assert solve('703497\n') == '571344231\n'
    print('OK')

if __name__ == '__main__':
    main()
