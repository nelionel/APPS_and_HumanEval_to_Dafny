import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n7 5 8 6 9\n') == 'Yes\n'
    assert solve('5\n-1 -2 0 0 -5\n') == 'No\n'
    assert solve('5\n5 4 3 2 1\n') == 'No\n'
    assert solve('5\n1000000000 0 0 0 0\n') == 'Yes\n'
    assert solve('5\n1000000000 1 0 -999999999 -1000000000\n') == 'Yes\n'
    assert solve('3\n998 244 353\n') == 'Yes\n'
    assert solve('3\n-1000000000 0 1000000000\n') == 'No\n'
    assert solve('5\n-1 -1 -1 -1 1\n') == 'Yes\n'
    assert solve('4\n-9763 530 3595 6660\n') == 'Yes\n'
    assert solve('4\n-253090305 36298498 374072642 711846786\n') == 'Yes\n'
    assert solve('5\n-186772848 -235864239 -191561068 -193955178 -243046569\n') == 'Yes\n'
    assert solve('5\n-954618456 -522919664 -248330428 -130850748 300848044\n') == 'Yes\n'
    assert solve('10\n4846 6705 2530 5757 5283 -944 -2102 -3260 -4418 2913\n') == 'No\n'
    assert solve('10\n-6568 -5920 -5272 -4624 -2435 -635 -2680 -2032 -1384 6565\n') == 'No\n'
    assert solve('20\n319410377 286827025 254243673 221660321 189076969 156493617 123910265 91326913 58743561 26160209 -6423143 -39006495 -71589847 -104173199 -136756551 -169339903 -201923255 -234506607 -267089959 -299673311\n') == 'No\n'
    assert solve('20\n-975467170 758268840 -975467171 758268839 -975467172 758268838 -975467173 758268837 -975467174 758268836 -975467175 758268835 -975467176 758268834 -975467177 758268833 -975467178 758268832 -975467179 758268831\n') == 'Yes\n'
    assert solve('4\n1 0 3 0\n') == 'No\n'
    assert solve('4\n100 2 3 4\n') == 'Yes\n'
    assert solve('5\n7 5 8 6 3\n') == 'No\n'
    assert solve('3\n1000000000 1000000000 -1000000000\n') == 'Yes\n'
    print('OK')

if __name__ == '__main__':
    main()
