method solve(input: string) returns (output: string)
{
    // Parse input string "w h k\n"
    var parts := input[..input.Length-1]; // Remove trailing newline
    var spacePos1 := 0;
    var spacePos2 := 0;
    
    // Find first space
    var i := 0;
    while i < parts.Length && parts[i] != ' '
    {
        i := i + 1;
    }
    spacePos1 := i;
    
    // Find second space
    i := spacePos1 + 1;
    while i < parts.Length && parts[i] != ' '
    {
        i := i + 1;
    }
    spacePos2 := i;
    
    var wStr := parts[..spacePos1];
    var hStr := parts[spacePos1+1..spacePos2];
    var kStr := parts[spacePos2+1..];
    
    var w := parseIntHelper(wStr);
    var h := parseIntHelper(hStr);
    var k := parseIntHelper(kStr);
    
    var result := solveHelper(w, h, k);
    output := intToString(result) + "\n";
}

method solveHelper(w: int, h: int, k: int) returns (result: int)
{
    var ans := 0;
    var curr_w := w;
    var curr_h := h;
    var i := 0;

    while i < k {
        ans := ans + curr_w * 2 + (curr_h - 2) * 2;
        curr_w := curr_w - 4;
        curr_h := curr_h - 4;
        i := i + 1;
    }

    return ans;
}

method parseIntHelper(s: string) returns (result: int)
{
    result := 0;
    var i := 0;
    while i < s.Length
    {
        result := result * 10 + (s[i] as int - '0' as int);
        i := i + 1;
    }
}

method intToString(n: int) returns (s: string)
{
    if n == 0 { return "0"; }
    s := "";
    var temp := n;
    while temp > 0
    {
        var digit := temp % 10;
        s := (digit as char + '0' as char) as string + s;
        temp := temp / 10;
    }
}

method {:test} Test1()
{
    var result := solve("3 3 1\n");
    expect result == "8\n";
}

method {:test} Test2()
{
    var result := solve("7 9 1\n");
    expect result == "28\n";
}

method {:test} Test3()
{
    var result := solve("7 9 2\n");
    expect result == "40\n";
}

method {:test} Test4()
{
    var result := solve("18 26 3\n");
    expect result == "204\n";
}

method {:test} Test5()
{
    var result := solve("63 34 8\n");
    expect result == "1072\n";
}

method {:test} Test6()
{
    var result := solve("100 100 25\n");
    expect result == "5100\n";
}

method {:test} Test7()
{
    var result := solve("4 3 1\n");
    expect result == "10\n";
}

method {:test} Test8()
{
    var result := solve("3 4 1\n");
    expect result == "10\n";
}

method {:test} Test9()
{
    var result := solve("3 10 1\n");
    expect result == "22\n";
}

method {:test} Test10()
{
    var result := solve("12 3 1\n");
    expect result == "26\n";
}

method {:test} Test11()
{
    var result := solve("4 4 1\n");
    expect result == "12\n";
}

method {:test} Test12()
{
    var result := solve("10 4 1\n");
    expect result == "24\n";
}

method {:test} Test13()
{
    var result := solve("4 12 1\n");
    expect result == "28\n";
}

method {:test} Test14()
{
    var result := solve("10 10 1\n");
    expect result == "36\n";
}

method {:test} Test15()
{
    var result := solve("10 10 2\n");
    expect result == "56\n";
}

method {:test} Test16()
{
    var result := solve("12 10 1\n");
    expect result == "40\n";
}

method {:test} Test17()
{
    var result := solve("10 12 2\n");
    expect result == "64\n";
}

method {:test} Test18()
{
    var result := solve("12 11 1\n");
    expect result == "42\n";
}

method {:test} Test19()
{
    var result := solve("11 12 2\n");
    expect result == "68\n";
}

method {:test} Test20()
{
    var result := solve("12 11 3\n");
    expect result == "78\n";
}