import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('chokudai\nchokudaiz\n') == 'Yes\n'
    assert solve('snuke\nsnekee\n') == 'No\n'
    assert solve('a\naa\n') == 'Yes\n'
    assert solve('c\nbc\n') == 'No\n'
    assert solve('irjgore\nqirjgore\n') == 'No\n'
    assert solve('iwiwi\niwiwiw\n') == 'Yes\n'
    assert solve('aaaaaaaaaa\naaaaaaaaaaa\n') == 'Yes\n'
    assert solve('vgxgpuamkx\nvgxgpuamkxk\n') == 'Yes\n'
    assert solve('zhkbp\nphykin\n') == 'No\n'
    assert solve('e\nzp\n') == 'No\n'
    assert solve('vfjaqmop\nodotkrjzr\n') == 'No\n'
    print('OK')

if __name__ == '__main__':
    main()
