method {:test} Test1()
{
    var result := solve("|[a:b:|]");
    expect result == 4;
}

method {:test} Test2()
{
    var result := solve("|]:[|:]");
    expect result == -1;
}

method {:test} Test3()
{
    var result := solve(":][:");
    expect result == -1;
}

method {:test} Test4()
{
    var result := solve(":[]:");
    expect result == -1;
}

method {:test} Test5()
{
    var result := solve("[[:]]");
    expect result == -1;
}

method {:test} Test6()
{
    var result := solve("[::]");
    expect result == 4;
}

method {:test} Test7()
{
    var result := solve("]:|:[");
    expect result == -1;
}

method {:test} Test8()
{
    var result := solve(":::::]");
    expect result == -1;
}

method {:test} Test9()
{
    var result := solve("::::]");
    expect result == -1;
}

method {:test} Test10()
{
    var result := solve("::][]");
    expect result == -1;
}

method {:test} Test11()
{
    var result := solve("[]");
    expect result == -1;
}

method {:test} Test12()
{
    var result := solve("[a|[::]");
    expect result == 4;
}

method {:test} Test13()
{
    var result := solve("dsfdsfds");
    expect result == -1;
}

method {:test} Test14()
{
    var result := solve(":[||]:");
    expect result == -1;
}

method {:test} Test15()
{
    var result := solve("::]");
    expect result == -1;
}

method {:test} Test16()
{
    var result := solve(":::]");
    expect result == -1;
}

method {:test} Test17()
{
    var result := solve("[||]");
    expect result == -1;
}

method {:test} Test18()
{
    var result := solve(":[[[:]]]:");
    expect result == -1;
}

method {:test} Test19()
{
    var result := solve("::]::[:]::[::");
    expect result == -1;
}

method {:test} Test20()
{
    var result := solve("[:|:]");
    expect result == 5;
}