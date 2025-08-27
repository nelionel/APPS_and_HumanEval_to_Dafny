method solve(input: string) returns (output: string)
{
    // Parse input to get n
    var n_str := "";
    var i := 0;
    while i < |input| && input[i] != '\n'
    {
        n_str := n_str + [input[i]];
        i := i + 1;
    }
    
    var n := 0;
    var j := 0;
    while j < |n_str|
    {
        n := n * 10 + (n_str[j] as int - '0' as int);
        j := j + 1;
    }
    
    // Call the actual solve method
    var minDays, maxDays := SolveActual(n);
    
    // Format output
    output := IntToString(minDays) + " " + IntToString(maxDays) + "\n";
}

method SolveActual(n: nat) returns (minDays: nat, maxDays: nat)
{
    var r := n % 7;
    var d := n / 7;

    minDays := 2 * d + (if r > 5 then r - 5 else 0);
    maxDays := 2 * d + (if r < 2 then r else 2);
}

method IntToString(n: nat) returns (s: string)
{
    if n == 0 {
        s := "0";
        return;
    }
    
    s := "";
    var temp := n;
    while temp > 0
    {
        var digit := temp % 10;
        s := [('0' as int + digit) as char] + s;
        temp := temp / 10;
    }
}

method {:test} Test14()
{
    var result := solve("14\n");
    expect result == "4 4\n";
}

method {:test} Test2()
{
    var result := solve("2\n");
    expect result == "0 2\n";
}

method {:test} Test1()
{
    var result := solve("1\n");
    expect result == "0 1\n";
}

method {:test} Test3()
{
    var result := solve("3\n");
    expect result == "0 2\n";
}

method {:test} Test4()
{
    var result := solve("4\n");
    expect result == "0 2\n";
}

method {:test} Test5()
{
    var result := solve("5\n");
    expect result == "0 2\n";
}

method {:test} Test6()
{
    var result := solve("6\n");
    expect result == "1 2\n";
}

method {:test} Test7()
{
    var result := solve("7\n");
    expect result == "2 2\n";
}

method {:test} Test8()
{
    var result := solve("8\n");
    expect result == "2 3\n";
}

method {:test} Test9()
{
    var result := solve("9\n");
    expect result == "2 4\n";
}

method {:test} Test10()
{
    var result := solve("10\n");
    expect result == "2 4\n";
}

method {:test} Test11()
{
    var result := solve("11\n");
    expect result == "2 4\n";
}

method {:test} Test12()
{
    var result := solve("12\n");
    expect result == "2 4\n";
}

method {:test} Test13()
{
    var result := solve("13\n");
    expect result == "3 4\n";
}

method {:test} Test1000000()
{
    var result := solve("1000000\n");
    expect result == "285714 285715\n";
}

method {:test} Test16()
{
    var result := solve("16\n");
    expect result == "4 6\n";
}

method {:test} Test17()
{
    var result := solve("17\n");
    expect result == "4 6\n";
}

method {:test} Test18()
{
    var result := solve("18\n");
    expect result == "4 6\n";
}

method {:test} Test19()
{
    var result := solve("19\n");
    expect result == "4 6\n";
}

method {:test} Test20()
{
    var result := solve("20\n");
    expect result == "5 6\n";
}