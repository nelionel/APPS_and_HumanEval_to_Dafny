import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1000 1000000\n') == '1011.060722383550382782399454922040\n'
    assert solve('1000 0\n') == '1000\n'
    assert solve('1000 1\n') == '1000.000011000\n'
    assert solve('1000 2\n') == '1000.000022000000121000\n'
    assert solve('10000 3\n') == '10000.000330000003630000013310000\n'
    assert solve('10000 2000000000\n') == '35849124123571.66604124267909180280\n'
    assert solve('4907 244618708\n') == '72346.60521729832602747499118899866\n'
    assert solve('9030 982505993\n') == '446019624.4250800721903194914485562\n'
    assert solve('4054 287739817\n') == '96047.41901816849953518710733057692\n'
    assert solve('1587 1941728048\n') == '2996928752532.893524588882808611548\n'
    print('OK')

if __name__ == '__main__':
    main()
