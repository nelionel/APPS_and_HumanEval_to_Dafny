import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 4\n') == 'No\n'
    assert solve('5 3\n') == 'Yes\n'
    assert solve('1 1\n') == 'Yes\n'
    assert solve('744 18\n') == 'No\n'
    assert solve('47879 10\n') == 'Yes\n'
    assert solve('1000000000000000000 1000000000000000000\n') == 'No\n'
    assert solve('657180569218773599 42\n') == 'Yes\n'
    assert solve('442762254977842799 30\n') == 'Yes\n'
    assert solve('474158606260730555 1\n') == 'Yes\n'
    assert solve('807873101233533988 39\n') == 'No\n'
    assert solve('423 7\n') == 'No\n'
    assert solve('264306177888923090 5\n') == 'No\n'
    assert solve('998857801526481788 87\n') == 'No\n'
    assert solve('999684044704565212 28\n') == 'No\n'
    assert solve('319575605003866172 71\n') == 'No\n'
    assert solve('755804560577415016 17\n') == 'No\n'
    assert solve('72712630136142067 356370939\n') == 'No\n'
    assert solve('807264258068668062 33080422\n') == 'No\n'
    assert solve('808090496951784190 311661970\n') == 'No\n'
    assert solve('808916740129867614 180178111\n') == 'No\n'
    print('OK')

if __name__ == '__main__':
    main()
