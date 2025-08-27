method solve(input: string) returns (output: string)
{
    // Parse input string to extract n and v
    var parts := SplitString(input);
    if |parts| >= 2 {
        var n := StringToInt(parts[0]);
        var v := StringToInt(parts[1]);
        var result := solve(n, v);
        output := IntToString(result) + "\n";
    } else {
        output := "";
    }
}

method {:test} Test1()
{
    var result := solve("4 2\n");
    expect result == "4\n";
}

method {:test} Test2()
{
    var result := solve("7 6\n");
    expect result == "6\n";
}

method {:test} Test3()
{
    var result := solve("10 3\n");
    expect result == "30\n";
}

method {:test} Test4()
{
    var result := solve("12 89\n");
    expect result == "11\n";
}

method {:test} Test5()
{
    var result := solve("32 15\n");
    expect result == "167\n";
}

method {:test} Test6()
{
    var result := solve("77 1\n");
    expect result == "2926\n";
}

method {:test} Test7()
{
    var result := solve("2 56\n");
    expect result == "1\n";
}

method {:test} Test8()
{
    var result := solve("100 100\n");
    expect result == "99\n";
}

method {:test} Test9()
{
    var result := solve("91 14\n");
    expect result == "3016\n";
}

method {:test} Test10()
{
    var result := solve("92 84\n");
    expect result == "119\n";
}

method {:test} Test11()
{
    var result := solve("42 41\n");
    expect result == "41\n";
}

method {:test} Test12()
{
    var result := solve("20 1\n");
    expect result == "190\n";
}

method {:test} Test13()
{
    var result := solve("50 1\n");
    expect result == "1225\n";
}

method {:test} Test14()
{
    var result := solve("20 79\n");
    expect result == "19\n";
}

method {:test} Test15()
{
    var result := solve("56 13\n");
    expect result == "958\n";
}

method {:test} Test16()
{
    var result := solve("84 15\n");
    expect result == "2429\n";
}

method {:test} Test17()
{
    var result := solve("7 100\n");
    expect result == "6\n";
}

method {:test} Test18()
{
    var result := solve("99 97\n");
    expect result == "99\n";
}

method {:test} Test19()
{
    var result := solve("97 99\n");
    expect result == "96\n";
}

method {:test} Test20()
{
    var result := solve("99 98\n");
    expect result == "98\n";
}

// Helper methods (these would need to be implemented)
method SplitString(s: string) returns (parts: seq<string>)
method StringToInt(s: string) returns (n: int)
method IntToString(n: int) returns (s: string)