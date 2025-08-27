import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\nabcabc\n') == 'Yes\n'
    assert solve('6\nabcadc\n') == 'No\n'
    assert solve('1\nz\n') == 'No\n'
    assert solve('100\ntttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttttt\n') == 'Yes\n'
    assert solve('100\nyyxyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy\n') == 'No\n'
    assert solve('99\nbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb\n') == 'No\n'
    assert solve('99\ndddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddaddddddddddddddddddddddddddddddddddd\n') == 'No\n'
    assert solve('86\nvgxgpuamkxkszhkbpphykinkezplvfjaqmopodotkrjvgxgpuamkxkszhkbpphykinkezplvfjaqmopodotkrj\n') == 'Yes\n'
    assert solve('94\nzrimlvumuarenexcfycebfurgvjyospdhvuyfvtvnrdyluazrimlvumuarenexcfycebeurgvjyospdhvuyfvtvnrdylua\n') == 'No\n'
    assert solve('2\naa\n') == 'Yes\n'
    assert solve('2\nkq\n') == 'No\n'
    print('OK')

if __name__ == '__main__':
    main()
