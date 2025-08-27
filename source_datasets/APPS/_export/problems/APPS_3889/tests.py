import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\naabddc\n') == 'Yes\n'
    assert solve('3\nabc\n') == 'No\n'
    assert solve('3\njjj\n') == 'Yes\n'
    assert solve('1\nd\n') == 'Yes\n'
    assert solve('26\nadtopxgnculmhfkezrwsvqbiyj\n') == 'No\n'
    assert solve('2\naz\n') == 'No\n'
    assert solve('5\nfnfvn\n') == 'Yes\n'
    assert solve('7\nkssssss\n') == 'Yes\n'
    assert solve('10\nuyouuzyyrb\n') == 'Yes\n'
    assert solve('3\ngcw\n') == 'No\n'
    assert solve('15\nnrnuugruronnsur\n') == 'Yes\n'
    assert solve('27\nmnpsweykjdvaxyiqtgcuzhbfrlo\n') == 'Yes\n'
    assert solve('2\naa\n') == 'Yes\n'
    assert solve('2\nba\n') == 'No\n'
    assert solve('3\naba\n') == 'Yes\n'
    assert solve('2\nzz\n') == 'Yes\n'
    assert solve('1\ne\n') == 'Yes\n'
    assert solve('4\nabab\n') == 'Yes\n'
    assert solve('4\nabcc\n') == 'Yes\n'
    assert solve('6\naabcde\n') == 'Yes\n'
    print('OK')

if __name__ == '__main__':
    main()
