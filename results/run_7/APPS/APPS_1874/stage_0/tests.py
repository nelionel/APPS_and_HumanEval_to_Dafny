import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 5 3\n') == '38.546168065709'
    assert solve('3 4 5\n') == '55.954779230131'
    assert solve('1 1 1\n') == '0.655056222989'
    assert solve('1000 1000 1000\n') == '655056222.989098310000'
    assert solve('999 997 998\n') == '650782658.915145640000'
    assert solve('1 999 1000\n') == '536498692.999083940000'
    assert solve('709 328 709\n') == '157775455.683012100000'
    assert solve('982 948 879\n') == '517178698.528754120000'
    assert solve('99 23 530\n') == '45004055.801775165000'
    assert solve('1 2 998\n') == '299697433.026884910000'
    print('OK')

if __name__ == '__main__':
    main()
