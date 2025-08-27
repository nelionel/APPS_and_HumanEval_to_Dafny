import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\ninsert 3\ngetMin 4\n') == '4\ninsert 3\nremoveMin\ninsert 4\ngetMin 4\n'
    assert solve('4\ninsert 1\ninsert 1\nremoveMin\ngetMin 2\n') == '6\ninsert 1\ninsert 1\nremoveMin\nremoveMin\ninsert 2\ngetMin 2\n'
    assert solve('1\ninsert 1\n') == '1\ninsert 1\n'
    assert solve('1\ngetMin 31\n') == '2\ninsert 31\ngetMin 31\n'
    assert solve('1\nremoveMin\n') == '2\ninsert 0\nremoveMin\n'
    assert solve('2\ninsert 2\ngetMin 2\n') == '2\ninsert 2\ngetMin 2\n'
    assert solve('2\ninsert 31\nremoveMin\n') == '2\ninsert 31\nremoveMin\n'
    assert solve('2\ngetMin 31\nremoveMin\n') == '3\ninsert 31\ngetMin 31\nremoveMin\n'
    assert solve('2\nremoveMin\ngetMin 31\n') == '4\ninsert 0\nremoveMin\ninsert 31\ngetMin 31\n'
    assert solve('8\ninsert 219147240\nremoveMin\ngetMin 923854124\nremoveMin\ngetMin -876779400\nremoveMin\ninsert 387686853\ngetMin 749998368\n') == '12\ninsert 219147240\nremoveMin\ninsert 923854124\ngetMin 923854124\nremoveMin\ninsert -876779400\ngetMin -876779400\nremoveMin\ninsert 387686853\nremoveMin\ninsert 749998368\ngetMin 749998368\n'
    assert solve('2\nremoveMin\ninsert 450653162\n') == '3\ninsert 0\nremoveMin\ninsert 450653162\n'
    assert solve('6\ninsert -799688192\ngetMin 491561656\nremoveMin\ninsert -805250162\ninsert -945439443\nremoveMin\n') == '8\ninsert -799688192\nremoveMin\ninsert 491561656\ngetMin 491561656\nremoveMin\ninsert -805250162\ninsert -945439443\nremoveMin\n'
    assert solve('9\ninsert 3\ninsert 4\ninsert 5\nremoveMin\ngetMin 3\nremoveMin\ngetMin 4\nremoveMin\ngetMin 5\n') == '10\ninsert 3\ninsert 4\ninsert 5\nremoveMin\ninsert 3\ngetMin 3\nremoveMin\ngetMin 4\nremoveMin\ngetMin 5\n'
    assert solve('9\ninsert 3\ninsert 4\ninsert 5\nremoveMin\ngetMin 5\nremoveMin\ngetMin 4\nremoveMin\ngetMin 3\n') == '12\ninsert 3\ninsert 4\ninsert 5\nremoveMin\nremoveMin\ngetMin 5\nremoveMin\ninsert 4\ngetMin 4\nremoveMin\ninsert 3\ngetMin 3\n'
    assert solve('1\ngetMin 0\n') == '2\ninsert 0\ngetMin 0\n'
    assert solve('3\ninsert 3\ninsert 4\ngetMin 4\n') == '4\ninsert 3\ninsert 4\nremoveMin\ngetMin 4\n'
    assert solve('3\ninsert 1\ninsert 2\ngetMin 2\n') == '4\ninsert 1\ninsert 2\nremoveMin\ngetMin 2\n'
    assert solve('3\ninsert -1\ninsert 0\ngetMin 0\n') == '4\ninsert -1\ninsert 0\nremoveMin\ngetMin 0\n'
    assert solve('2\ninsert 0\ngetMin 0\n') == '2\ninsert 0\ngetMin 0\n'
    assert solve('1\ninsert -1\n') == '1\ninsert -1\n'
    print('OK')

if __name__ == '__main__':
    main()
