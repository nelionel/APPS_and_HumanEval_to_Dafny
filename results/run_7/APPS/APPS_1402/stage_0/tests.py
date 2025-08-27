import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n90\n09\n') == '1\n'
    assert solve('2\n11\n55\n') == '0\n'
    assert solve('5\n?????\n?????\n') == '993531194\n'
    assert solve('10\n104?3?1??3\n?1755?1??7\n') == '91015750\n'
    assert solve('10\n6276405116\n6787?352?9\n') == '46\n'
    assert solve('10\n0844033584\n0031021311\n') == '0\n'
    assert solve('10\n???0?19?01\n957461????\n') == '983368000\n'
    assert solve('10\n8703870339\n994987934?\n') == '9\n'
    assert solve('10\n?8?528?91?\n45??06???1\n') == '980398000\n'
    assert solve('10\n8030456630\n83406?6890\n') == '5\n'
    assert solve('1\n?\n?\n') == '0\n'
    assert solve('2\n12\n?9\n') == '1\n'
    assert solve('3\n??1\n?12\n') == '890\n'
    assert solve('3\n?12\n??1\n') == '890\n'
    assert solve('5\n??15?\n?32??\n') == '939500\n'
    assert solve('5\n??25?\n?32??\n') == '812550\n'
    assert solve('5\n??55?\n?32??\n') == '872950\n'
    assert solve('5\n?32??\n??55?\n') == '872950\n'
    print('OK')

if __name__ == '__main__':
    main()
