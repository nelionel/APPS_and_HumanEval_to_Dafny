import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('a\nu\n') == 'Yes\n'
    assert solve('abc\nukm\n') == 'Yes\n'
    assert solve('akm\nua\n') == 'No\n'
    assert solve('u\nd\n') == 'No\n'
    assert solve('aaaaaeeeeeiiiiiooooouuuuu\naeiouaeiouaeiouaeiouaeiou\n') == 'Yes\n'
    assert solve('aaaaaeeeeeiiiiiooooouuuuu\nqwrtysdfghjklzxcvbnmplmjk\n') == 'No\n'
    assert solve('zenudggmyopddhszhrbmftgzmjorabhgojdtfnzxjkayjlkgczsyshczutkdchiytqlfsevymipufxkxojlvkkqxvjhpjmcxeiluua\nblcdiwjphlpzwvknsyvbcodpyktizgatrlieiikktghixbikehsiknjuateltwkyyhgabygwtclyeyquaoiqnypoxnvyzvyhfejole\n') == 'No\n'
    assert solve('oihjee\naedcouklbbbcccvfgjkl\n') == 'No\n'
    assert solve('abcdefghikl\njhg\n') == 'No\n'
    assert solve('eeiaoouoouaiaiizjgkmwdqsgvqltfylymtdfrggphtfcaieiuueouaeieeiuuieuieaaeueiaeuaaiuiauueuiuieeaaoudymrtstxqsa\nouiiuaaaieiaueetzfpsncxlscpkwjlqymqqyckydhrhweueoeoeaauiiuaeauueuioueuioeoeoooeeuieoiouaieeuieegmrhdbfwttu\n') == 'Yes\n'
    assert solve('eieoiiieaiuiiauieeuoueeoudljpjrpxdtqkrdfmhktpqrnkmyggywglpfpfmhrbaiioeuaieaouaoioaiuoiuueuaoouaeeoaaaueauueeiuaueuaeouiaaaieeaeiuouoiooauuoeauaiaoouuauuuuocqschpcxrxrgrcsjmwcbyfvtdxqtwha\naoeaoaoueieeioooiaooeoeoitvplxwkprykbhvxylcnxrhpgqclyjgfpzdpqwlcvouooeueoouieioeuouieoaaueuiiiaeoiaeueoiaioaioauiuuuuiaieauaeaieeeueouaeoaoeouuoioaaooaeiiopwbyvkywxvqqtxnzpswdwtzywfpslju\n') == 'Yes\n'
    assert solve('oujhgi\nabklpoooeisididisicmdmscdcdsa\n') == 'No\n'
    assert solve('zdfouibgjjjkjkkkklllllalllalas\nrtgaoufk\n') == 'No\n'
    assert solve('f\nk\n') == 'Yes\n'
    assert solve('z\no\n') == 'No\n'
    assert solve('ab\nba\n') == 'No\n'
    assert solve('ak\nka\n') == 'No\n'
    assert solve('abab\nbaba\n') == 'No\n'
    assert solve('aab\nbaa\n') == 'No\n'
    assert solve('ka\nak\n') == 'No\n'
    print('OK')

if __name__ == '__main__':
    main()
