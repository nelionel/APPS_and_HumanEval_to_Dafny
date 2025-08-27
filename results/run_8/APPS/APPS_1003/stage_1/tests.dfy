method {:test} Test1()
{
    var result := solve(2, 2);
    expect result == 3;
}

method {:test} Test2()
{
    var result := solve(9, 3);
    expect result == 13;
}

method {:test} Test3()
{
    var result := solve(1, 2);
    expect result == 1;
}

method {:test} Test4()
{
    var result := solve(2, 3);
    expect result == 2;
}

method {:test} Test5()
{
    var result := solve(1, 99);
    expect result == 1;
}

method {:test} Test6()
{
    var result := solve(4, 4);
    expect result == 5;
}

method {:test} Test7()
{
    var result := solve(10, 2);
    expect result == 19;
}

method {:test} Test8()
{
    var result := solve(10, 9);
    expect result == 11;
}

method {:test} Test9()
{
    var result := solve(100, 100);
    expect result == 101;
}

method {:test} Test10()
{
    var result := solve(2, 27);
    expect result == 2;
}

method {:test} Test11()
{
    var result := solve(99, 100);
    expect result == 99;
}

method {:test} Test12()
{
    var result := solve(99, 2);
    expect result == 197;
}

method {:test} Test13()
{
    var result := solve(100, 3);
    expect result == 149;
}

method {:test} Test14()
{
    var result := solve(98, 3);
    expect result == 146;
}

method {:test} Test15()
{
    var result := solve(4, 4);
    expect result == 5;
}

method {:test} Test16()
{
    var result := solve(100, 2);
    expect result == 199;
}

method {:test} Test17()
{
    var result := solve(62, 4);
    expect result == 82;
}

method {:test} Test18()
{
    var result := solve(99, 10);
    expect result == 109;
}

method {:test} Test19()
{
    var result := solve(100, 5);
    expect result == 124;
}

method {:test} Test20()
{
    var result := solve(80, 80);
    expect result == 81;
}