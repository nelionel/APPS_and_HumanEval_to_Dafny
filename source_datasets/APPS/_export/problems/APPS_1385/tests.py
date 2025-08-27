import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('"RUn.exe O" "" "   2ne, " two! . " "\n') == '<RUn.exe O>\n<>\n<   2ne, >\n<two!>\n<.>\n< >\n'
    assert solve('   firstarg   second   ""    \n') == '<firstarg>\n<second>\n<>\n'
    assert solve('   " "   \n') == '< >\n'
    assert solve('   a   "   " a   ""  a          \n') == '<a>\n<   >\n<a>\n<>\n<a>\n'
    assert solve('A\n') == '<A>\n'
    assert solve('""\n') == '<>\n'
    assert solve('" "\n') == '< >\n'
    assert solve('" " "wu"   "" " " ""  ""  ""  \n') == '< >\n<wu>\n<>\n< >\n<>\n<>\n<>\n'
    assert solve('"7" "W " "" "" "a "  "" "" "" y  \n') == '<7>\n<W >\n<>\n<>\n<a >\n<>\n<>\n<>\n<y>\n'
    assert solve('"" ""   ". " "A" ""  "" "" k  ""  \n') == '<>\n<>\n<. >\n<A>\n<>\n<>\n<>\n<k>\n<>\n'
    assert solve(' "" ZX "" "" "b" "" "  " C "" "" ""\n') == '<>\n<ZX>\n<>\n<>\n<b>\n<>\n<  >\n<C>\n<>\n<>\n<>\n'
    assert solve(' ""  N 3 "" "4"  "A"  "k" " " "" "" \n') == '<>\n<N>\n<3>\n<>\n<4>\n<A>\n<k>\n< >\n<>\n<>\n'
    assert solve('B\n') == '<B>\n'
    assert solve('b \n') == '<b>\n'
    assert solve('j  \n') == '<j>\n'
    assert solve(' ""\n') == '<>\n'
    assert solve('  Lii\n') == '<Lii>\n'
    assert solve(' m Z "" " p"\n') == '<m>\n<Z>\n<>\n< p>\n'
    print('OK')

if __name__ == '__main__':
    main()
