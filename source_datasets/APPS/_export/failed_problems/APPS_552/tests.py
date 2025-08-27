import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6 5\naabbaa\nbaaaab\naaaaa\n') == '4\n'
    assert solve('5 4\nazaza\nzazaz\nazaz\n') == '11\n'
    assert solve('9 12\nabcabcabc\nxyzxyzxyz\nabcabcayzxyz\n') == '2\n'
    assert solve('1 2\nt\nt\ntt\n') == '1\n'
    assert solve('20 40\nxxxxxxxxxxxxxxxxxxxx\nxxxxxxxxxxxxxxxxxxxx\nxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx\n') == '1\n'
    assert solve('20 27\nmmmmmmmmmmmmmmmmmmmm\nmmmmmmmmmmmmmmmmmmmm\nmmmmmmmmmmmmmmmmmmmmmmmmmmm\n') == '560\n'
    assert solve('20 2\nrrrrrrrrrrrrrrrrrrrr\nrrrrrrrrrrrrrrrrrrrr\nrr\n') == '20\n'
    assert solve('20 10\naaaaaaaaaamaaaaaaaax\nfaaaaaaaaaaaaaaaaaaa\naaaaaaaaaa\n') == '561\n'
    assert solve('20 31\npspsppspsppsppspspps\nspspsspspsspsspspssp\npspsppsppspsppspsspspsspsspspss\n') == '3\n'
    assert solve('19 13\nfafaffafaffaffafaff\nafafaafafaafaafafaa\nfafafafafaafa\n') == '3\n'
    assert solve('20 23\nzizizzizizzizzizizzi\niziziizizpiziiziziiz\nzizizzizzizizziiziziizi\n') == '1\n'
    assert solve('20 17\nkpooixkpooixkpokpowi\noixtpooixkpooixoixkp\npooixkpoixkpooixk\n') == '0\n'
    assert solve('20 25\nzvozvozvozvozvozvozv\nozvozvozvozvozvozvoz\nzvozvozvozvozvozvozvozvoz\n') == '126\n'
    assert solve('20 40\ngvgvgvgvgvgvgvgvgvgv\ngvgvgvgvgvgvgvgvgvgv\ngvgvgvgvgvgvgvgvgvgvgvgvgvgvgvgvgvgvgvgv\n') == '1\n'
    assert solve('20 35\ncyvvqscyvvqscyvvqscy\nscyvvqscyvvqscyvvqsc\nvqscyvvqscyvvqscyvvqscyvvqscyvvqscy\n') == '0\n'
    assert solve('20 6\ndqgdqgdqydqgdqgqqgdq\ndqtdqgdqgdqgdqgdfgdq\ndqgdqg\n') == '13\n'
    assert solve('20 40\nypqwnaiotllzrsoaqvau\nzjveavedxiqzzusesven\nypqwnaiotllzrsoaqvauzjveavedxiqzzusesven\n') == '1\n'
    assert solve('20 40\nxdjlcpeaimrjukhizoan\nobkcqzkcrvxxfbrvzoco\nxdrlcpeaimrjukhizoanobkcqzkcrvxxfbrvzoco\n') == '0\n'
    assert solve('20 22\nxsxxsxssxsxxssxxsxss\nxssxsxxssxxsxssxxssx\nxxsxssxsxxssxxsxssxsxx\n') == '4\n'
    assert solve('20 15\nwwawaawwaawawwaawwaw\nawawwawaawhaawcwwawa\nwwawaawwaawawwa\n') == '14\n'
    print('OK')

if __name__ == '__main__':
    main()
