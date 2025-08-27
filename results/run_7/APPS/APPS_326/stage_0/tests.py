import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\nba 3\nabc 4\ncbaa 5\n') == '7\n'
    assert solve('2\nabcab 5\ncba 3\n') == '11\n'
    assert solve('4\nab 5\ncba 3\na 12\nab 10\n') == '8\n'
    assert solve('2\nabc 1\nab 2\n') == '-1\n'
    assert solve('8\ncbdd 389885279\nadcdcc 847639832\nbcbbbbc 990046360\ndcbbaca 99970369\ncbbacdc 260253457\ndddbdc 155820514\nbdcab 529609633\nbcbbd 61329925\n') == '-1\n'
    assert solve('10\nacabaa 78261382\ncacaa 497417225\nabbccac 220123483\naccbba 66259481\nccccb 101617835\nbcbccc 471600823\naccaaba 654501441\naaaba 381616727\nbababcc 4778556\nccab 546319595\n') == '286382964\n'
    assert solve('40\naaaaaaa 750307776\nbbabaa 564650293\nbbbaba 485878855\nabba 555740559\naaabb 206644901\nbbbb 446161746\nbabaabb 675034465\nbbaba 114764085\nabaaaaa 999033929\nbaabb 895456035\naaba 971580525\naabaa 734327045\nabab 403922695\naaabba 33158496\nabaaa 126681136\naaababb 341368575\nbbababb 457781599\nbbabbb 547908912\nbaababa 647130405\naabbbaa 673721435\nabbba 200827311\naaba 193295984\nbababaa 576330191\naaaaab 884634918\naaaabb 156860089\nabaabb 388755611\naababab 52951985\naaaabb 718839712\nbbaa 737653214\naaab 129910973\nbbaaa 592478498\nbabbba 872170642\naabb 8107993\naabaaa 846276479\nbaab 774815328\nabbbb 111176706\naabb 824151486\nbababb 233250652\naababaa 645422120\nbbbaaa 146953450\n') == '200827311\n'
    assert solve('39\nbbbbbab 865330150\nabbaaa 301581888\nbbbbba 717667895\nbbbaaaa 889421777\nababbb 184681714\nbaabba 388305215\naabb 612079236\nabbabab 246916038\naaaba 454253365\nbbbb 662188866\naaaab 703471918\nbbbbaa 141896900\nbbab 968420866\nbbaba 485444834\nbaba 80833253\nbbaaa 378263794\nbaab 158749071\nabaaaab 392188344\naaab 26134204\naaaaaa 362019843\nbabab 606674314\nabbbaa 863208610\nbbaabba 820554905\naaaaa 392046985\nbbbaab 969112832\naaaa 455550833\nbaaabaa 311269911\naabaa 170770576\naaabb 278420058\nbaab 616267097\nabbba 232761944\naaab 84703285\nbaaa 190163302\naabb 636391052\nabba 594134984\nababab 75956532\naabbabb 460091986\nabba 823485979\nabaaa 632728443\n') == '158749071\n'
    assert solve('37\naddhf 831775166\niiicae 92024309\ngfbbb 114765630\nieefcgg 170603032\nfgebicg 371108840\niiiib 51291357\nedibhb 395483367\nafiabfg 667989356\ngbhecbd 974512932\nfhgd 491264692\nfeiahfg 977089951\nfdgbad 754637896\nagdd 242308570\nbhggaeb 221847775\nfgdgga 863097312\nedhbgc 240695380\nbbiii 462710096\nbdfbecf 7342774\niffbac 492895669\nafbe 117748235\ngaafbfg 602057676\ngbhb 697771623\nhabaed 788612043\niabcdd 706472877\ngdai 204970501\nfhgfic 799582824\ndcee 520307806\ngefcdbg 214793718\ndgda 163190893\ndbibf 981113447\ncgegegf 134711654\nhgfagbi 384106977\neche 917006770\nbdbhia 298162447\nacfi 705456455\nhihii 568830755\ngbidagf 251026528\n') == '-1\n'
    assert solve('2\nbabje 11705187\njjdjc 229793824\n') == '-1\n'
    assert solve('46\ndacfa 393680647\nacebhc 497863616\nbefaabg 918927682\naaab 463467742\ndgedc 162538145\nebfd 635533015\nabcfed 695991\ndfhgh 483174784\ndhdfc 714740947\naege 342738917\ngdgad 429774089\nfbbfcc 348905899\nbgfhbaf 619955397\ndgch 389079126\neadedgc 450830925\nfhbd 844372647\nfghefeb 466799655\nfhddgb 912593167\ngaad 961546569\ngecdegh 679859525\ngbfdgh 141115941\nchegecd 545182597\ndfageh 577178879\ndhdcagh 973046076\ngafe 788597706\nddaeac 355777758\ncggc 527526564\nbfcd 52919313\neegceg 604211902\nfgde 436854919\ncbgdhhg 53402637\nhhge 569465447\neghcg 205918012\ndbdg 650498294\nheefg 199830425\ncgcadh 378633824\nagccf 629080284\naffhc 618377394\nabdbdc 326040239\nbedc 622042727\ncgbc 327875565\ncgcbb 535927702\necdh 672371298\nacacf 625765645\ngafe 119728156\nbbbff 982101310\n') == '527526564\n'
    assert solve('3\nbbaabaa 442895494\nbabaaa 835654004\naabab 388423218\n') == '1224077222\n'
    assert solve('3\nfbfe 770800880\nbaabe 480217039\nbbbdbda 939556995\n') == '-1\n'
    assert solve('8\ncaaabc 448273289\ncbae 661420585\ncceade 143442970\ncdbaea 704393688\nbddbae 251892810\nebcd 667260064\naadae 523428159\ndbdbb 570139035\n') == '-1\n'
    assert solve('23\necfcd 292831994\nbdhb 357014814\ngfda 426256277\nafhcaa 661613652\negfhee 337608034\nabhb 349330223\nhahbhfb 386013063\nfbdbhaf 977633248\nddefdbd 34391884\ndfbhhhd 579479731\nbfhdh 380892808\nbhafehf 978122877\nbgbeaeb 131674582\nhhaee 94438393\nfcgac 259271270\nhbaafga 563196881\nebgh 229982702\ngffehdb 469710230\nfhdc 102266101\ndbbb 28378310\nfcbbfab 402167009\ndgaffga 451861000\nbfeg 108812736\n') == '-1\n'
    assert solve('10\ncbdfa 958776888\nabfbc 22213682\ncebadd 706289505\ncabecab 206004180\nbddfac 725279470\ndfdf 318381180\ncceeae 193880456\neeace 315281474\ndeae 751585341\ncafb 687077006\n') == '-1\n'
    assert solve('13\nfcgbia 487701425\ngiib 190348286\ngidchfg 734019526\nghch 703785468\ndiiadh 860527530\ndaaid 927783415\ncbaf 326746891\nabhg 951018749\ngebg 847197819\negfeeh 263995636\ncgefacf 846752389\nfeeibg 518851799\nfidfc 908759387\n') == '-1\n'
    assert solve('32\ndbde 770711199\nbecffe 439053288\ndecd 635501393\ndbdabe 971223869\nabbcea 592877398\nfacfd 652008601\neebbef 170201633\nacdbac 627770951\nadcaddd 713035159\nccdcce 493211980\nfeaa 399198442\ndccb 640490744\nedbddeb 968749967\nabfedeb 249182670\nadcb 359578345\ndcfee 888028359\nbefbcfe 864994149\nbcecf 298272892\neabd 417957807\nddbdff 680670434\nbbcecd 275529\ncdfab 769760140\ncecb 478781543\nfdbce 445038734\nfcbbde 996517993\nfabde 735885144\ndafac 434796494\nfdcffa 533507489\nbbfea 418290303\neeced 532816571\ndebc 691143792\nfbbac 607341887\n') == '777054435\n'
    assert solve('2\nbbaabaa 868413188\nbabaa 554806248\n') == '-1\n'
    assert solve('7\ndaeeaed 964437113\neeaa 892086798\naeedb 898928185\neebbec 157982059\nbdeee 899359275\nebbd 821521378\nccabd 512173818\n') == '-1\n'
    print('OK')

if __name__ == '__main__':
    main()
