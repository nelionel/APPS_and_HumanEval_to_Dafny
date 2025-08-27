method solve(input: string) returns (result: string)
{
    // Parse input to extract string s and integer k
    var lines := SplitLines(input);
    if |lines| < 2 {
        result := "NO\n";
        return;
    }
    
    var s := lines[0];
    var k := ParseInt(lines[1]);
    
    var answer := solve(s, k);
    result := answer + "\n";
}

method SplitLines(input: string) returns (lines: seq<string>)
{
    lines := [];
    var current := "";
    var i := 0;
    
    while i < |input|
    {
        if input[i] == '\n' {
            lines := lines + [current];
            current := "";
        } else {
            current := current + [input[i]];
        }
        i := i + 1;
    }
    
    if |current| > 0 {
        lines := lines + [current];
    }
}

method ParseInt(s: string) returns (result: int)
{
    result := 0;
    var i := 0;
    while i < |s|
    {
        if '0' <= s[i] <= '9' {
            result := result * 10 + (s[i] as int - '0' as int);
        }
        i := i + 1;
    }
}

method {:test} TestCase1()
{
    var result := solve("saba\n2\n");
    expect result == "NO\n";
}

method {:test} TestCase2()
{
    var result := solve("saddastavvat\n2\n");
    expect result == "YES\n";
}

method {:test} TestCase3()
{
    var result := solve("aaaaaaaaaa\n3\n");
    expect result == "NO\n";
}

method {:test} TestCase4()
{
    var result := solve("aaaaaa\n3\n");
    expect result == "YES\n";
}

method {:test} TestCase5()
{
    var result := solve("abaacca\n2\n");
    expect result == "NO\n";
}

method {:test} TestCase6()
{
    var result := solve("a\n1\n");
    expect result == "YES\n";
}

method {:test} TestCase7()
{
    var result := solve("princeofpersia\n1\n");
    expect result == "NO\n";
}

method {:test} TestCase8()
{
    var result := solve("xhwbdoryfiaxglripavycmxmcejbcpzidrqsqvikfzjyfnmedxrvlnusavyhillaxrblkynwdrlhthtqzjktzkullgrqsolqssocpfwcaizhovajlhmeibhiuwtxpljkyyiwykzpmazkkzampzkywiyykjlpxtwuihbiemhljavohziacwfpcossqlosqrgllukztkjzqththlrdwnyklbrxallihyvasunlvrxdemnfyjzfkivqsqrdizpcbjecmxmcyvapirlgxaifyrodbwhx\n1\n");
    expect result == "YES\n";
}

method {:test} TestCase9()
{
    var result := solve("yfhqnbzaqeqmcvtsbcdn\n456\n");
    expect result == "NO\n";
}

method {:test} TestCase10()
{
    var result := solve("lgsdfiforlqrohhjyzrigewkigiiffvbyrapzmjvtkklndeyuqpuukajgtguhlarjdqlxksyekbjgrmhuyiqdlzjqqzlxufffpelyptodwhvkfbalxbufrlcsjgxmfxeqsszqghcustqrqjljattgvzynyvfbjgbuynbcguqtyfowgtcbbaywvcrgzrulqpghwoflutswu\n584\n");
    expect result == "NO\n";
}

method {:test} TestCase11()
{
    var result := solve("awlrhmxxivqbntvtapwkdkunamcqoerfncfmookhdnuxtttlxmejojpwbdyxirdsjippzjhdrpjepremruczbedxrjpodlyyldopjrxdebzcurmerpejprdhjzppijsdrixydbwpjojemxltttxundhkoomfcnfreoqcmanukdkwpatvtnbqvixxmhrlwa\n1\n");
    expect result == "YES\n";
}

method {:test} TestCase12()
{
    var result := solve("kafzpsglcpzludxojtdhzynpbekzssvhzizfrboxbhqvojiqtjitrackqccxgenwwnegxccqkcartijtqijovqhbxobrfzizhvsszkebpnyzhdtjoxdulzpclgspzfakvcbbjejeubvrrzlvjjgrcprntbyuakoxowoybbxgdugjffgbtfwrfiobifrshyaqqayhsrfiboifrwftbgffjgudgxbbyowoxokauybtnrpcrgjjvlzrrvbuejejbbcv\n2\n");
    expect result == "YES\n";
}

method {:test} TestCase13()
{
    var result := solve("zieqwmmbrtoxysvavwdemmdeatfrolsqvvlgphhhmojjfxfurtuiqdiilhlcwwqedlhblrzmvuoaczcwrqzyymiggpvbpkycibsvkhytrzhguksxyykkkvfljbbnjblylftmqxkojithwsegzsaexlpuicexbdzpwesrkzbqltxhifwqcehzsjgsqbwkujvjbjpqxdpmlimsusumizizpyigmkxwuberthdghnepyrxzvvidxeafwylegschhtywvqsxuqmsddhkzgkdiekodqpnftdyhnpicsnbhfxemxllvaurkmjvtrmqkulerxtaolmokiqqvqgechkqxmendpmgxwiaffcajmqjmvrwryzxujmiasuqtosuisiclnv\n8\n");
    expect result == "NO\n";
}

method {:test} TestCase14()
{
    var result := solve("syghzncbi\n829\n");
    expect result == "NO\n";
}

method {:test} TestCase15()
{
    var result := solve("ljpdpstntznciejqqtpysskztdfawuncqzwwfefrfsihyrdopwawowshquqnjhesxszuywezpebpzhtopgngrnqgwnoqhyrykojguybvdbjpfpmvkxscocywzsxcivysfrrzsonayztzzuybrkiombhqcfkszyscykzistiobrpavezedgobowjszfadcccmxyqehmkgywiwxffibzetb\n137\n");
    expect result == "NO\n";
}

method {:test} TestCase16()
{
    var result := solve("eytuqriplfczwsqlsnjetfpzehzvzayickkbnfqddaisfpasvigwtnvbybwultsgrtjbaebktvubwofysgidpufzteuhuaaqkhmhguockoczlrmlrrzouvqtwbcchxxiydbohnvrmtqjzhkfmvdulojhdvgwudvidpausvfujkjprxsobliuauxleqvsmz\n253\n");
    expect result == "NO\n";
}

method {:test} TestCase17()
{
    var result := solve("xkaqgwabuilhuqwhnrdtyattmqcjfbiqodjlwzgcyvghqncklbhnlmagvjvwysrfryrlmclninogumjfmyenkmydlmifxpkvlaapgnfarejaowftxxztshsesjtsgommaeslrhronruqdurvjesydrzmxirmxumrcqezznqltngsgdcthivdnjnshjfujtiqsltpttgbljfcbqsfwbzokciqlavrthgaqbzikpwwsebzwddlvdwrmztwmhcxdinwlbklwmteeybbdbzevfbsrtldapulwgusuvnreiflkytonzmervyrlbqhzapgxepwauaiwygpxarfeyqhimzlxntjuaaigeisgrvwgbhqemqetzyallzaoqprhzpjibkutgwrodruqu\n857\n");
    expect result == "NO\n";
}

method {:test} TestCase18()
{
    var result := solve("rbehjxpblnzfgeebpkvzznwtzszghjuuxovreapmwehqyjymrkmksffbdpbdyegulabsmjiykeeqtuvqqyxlitpxjdpwmqtlmudqsksgwqekvwfjdsggzajcpsyserkctpbajgzdbiqaekfaepnecezdzamqszpwfvhlannszgaiewvcdnnvzhblmuzjtqeyjcqjqoxatavavokyxokuxwuqueskktxnxraihnqovrfykpzsyjmrhqsvbobzsnfqwvdwatvjxaubtiwhgvrqwjhgfnauqegqmcwnaruinplmtmxhvohhqgvcatsdqiwkvslhqzqevdgdhpijjevuyuitnixdjhwlmjsstmugownjdhvxueg\n677\n");
    expect result == "NO\n";
}

method {:test} TestCase19()
{
    var result := solve("a\n3\n");
    expect result == "NO\n";
}

method {:test} TestCase20()
{
    var result := solve("aa\n2\n");
    expect result == "YES\n";
}