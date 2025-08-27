method solve(input: string) returns (output: string)
{
    var lines := SplitLines(input);
    if |lines| < 3 { 
        output := "NO\n"; 
        return; 
    }
    
    var n := ParseInt(lines[0]);
    var l := ParseIntArray(lines[1]);
    var r := ParseIntArray(lines[2]);
    
    if |l| != n || |r| != n {
        output := "NO\n";
        return;
    }
    
    var (success, result) := solve(n, l, r);
    
    if success {
        output := "YES\n";
        for i := 0 to |result| {
            output := output + ToString(result[i]) + " ";
        }
    } else {
        output := "NO\n";
    }
}

method {:test} Test1()
{
    var result := solve("5\n0 0 1 1 2\n2 0 1 0 0\n");
    expect result == "YES\n3 5 3 4 3 ";
}

method {:test} Test2()
{
    var result := solve("4\n0 0 2 0\n1 1 1 1\n");
    expect result == "NO\n";
}

method {:test} Test3()
{
    var result := solve("3\n0 0 0\n0 0 0\n");
    expect result == "YES\n3 3 3 ";
}

method {:test} Test4()
{
    var result := solve("1\n0\n0\n");
    expect result == "YES\n1 ";
}

method {:test} Test5()
{
    var result := solve("5\n0 0 0 0 0\n0 0 0 0 0\n");
    expect result == "YES\n5 5 5 5 5 ";
}

method {:test} Test6()
{
    var result := solve("3\n0 0 1\n1 0 0\n");
    expect result == "YES\n2 3 2 ";
}

method {:test} Test7()
{
    var result := solve("20\n0 1 1 1 1 1 4 4 4 4 4 0 5 5 5 5 5 5 5 5\n0 4 4 1 1 1 1 1 1 1 1 0 0 0 0 0 0 0 0 0\n");
    expect result == "YES\n20 15 15 18 18 18 15 15 15 15 15 20 15 15 15 15 15 15 15 15 ";
}

method {:test} Test8()
{
    var result := solve("30\n0 0 0 2 0 1 1 1 6 0 7 7 0 0 9 4 10 8 11 8 8 8 8 4 9 9 18 9 0 20\n20 10 10 18 0 4 4 4 14 0 13 13 0 0 11 1 10 2 9 2 2 2 2 1 1 1 2 1 0 0\n");
    expect result == "YES\n10 20 20 10 30 25 25 25 10 30 10 10 30 30 10 25 10 20 10 20 20 20 20 25 20 20 10 20 30 10 ";
}

method {:test} Test9()
{
    var result := solve("50\n0 0 2 3 2 4 4 4 0 5 5 10 4 6 6 13 13 13 3 14 14 7 15 7 7 7 5 8 8 8 22 22 3 23 6 24 10 25 25 10 10 3 28 28 0 29 8 4 14 32\n0 0 7 29 2 10 10 10 0 9 9 22 5 8 8 19 19 19 1 18 18 7 17 7 7 7 4 6 6 6 10 10 1 9 3 8 4 7 7 4 4 1 4 4 0 3 1 0 0 0\n");
    expect result == "YES\n50 50 41 18 46 36 36 36 50 36 36 18 41 36 36 18 18 18 46 18 18 36 18 36 36 36 41 36 36 36 18 18 46 18 41 18 36 18 18 36 36 46 18 18 50 18 41 46 36 18 ";
}

method {:test} Test10()
{
    var result := solve("1\n1\n0\n");
    expect result == "NO\n";
}

method {:test} Test11()
{
    var result := solve("1\n0\n1\n");
    expect result == "NO\n";
}

method {:test} Test12()
{
    var result := solve("1\n1\n1\n");
    expect result == "NO\n";
}

method {:test} Test13()
{
    var result := solve("2\n1 0\n0 0\n");
    expect result == "NO\n";
}

method {:test} Test14()
{
    var result := solve("2\n0 2\n0 0\n");
    expect result == "NO\n";
}

method {:test} Test15()
{
    var result := solve("2\n0 1\n0 0\n");
    expect result == "YES\n2 1 ";
}

method {:test} Test16()
{
    var result := solve("2\n0 0\n1 0\n");
    expect result == "YES\n1 2 ";
}

method {:test} Test17()
{
    var result := solve("2\n0 0\n0 2\n");
    expect result == "NO\n";
}

method {:test} Test18()
{
    var result := solve("2\n0 0\n0 1\n");
    expect result == "NO\n";
}

method {:test} Test19()
{
    var result := solve("2\n1 1\n0 1\n");
    expect result == "NO\n";
}

method {:test} Test20()
{
    var result := solve("2\n1 0\n1 1\n");
    expect result == "NO\n";
}

// Helper methods for string parsing
method SplitLines(s: string) returns (lines: seq<string>)
{
    lines := [];
    var current := "";
    var i := 0;
    while i < |s| {
        if s[i] == '\n' {
            lines := lines + [current];
            current := "";
        } else {
            current := current + [s[i]];
        }
        i := i + 1;
    }
    if |current| > 0 {
        lines := lines + [current];
    }
}

method ParseInt(s: string) returns (n: int)
{
    n := 0;
    var i := 0;
    while i < |s| && '0' <= s[i] <= '9' {
        n := n * 10 + (s[i] as int - '0' as int);
        i := i + 1;
    }
}

method ParseIntArray(s: string) returns (arr: seq<int>)
{
    arr := [];
    var current := "";
    var i := 0;
    while i < |s| {
        if s[i] == ' ' {
            if |current| > 0 {
                var n := ParseInt(current);
                arr := arr + [n];
                current := "";
            }
        } else {
            current := current + [s[i]];
        }
        i := i + 1;
    }
    if |current| > 0 {
        var n := ParseInt(current);
        arr := arr + [n];
    }
}

method ToString(n: int) returns (s: string)
{
    if n == 0 {
        s := "0";
        return;
    }
    s := "";
    var num := n;
    while num > 0 {
        var digit := num % 10;
        s := [('0' as int + digit) as char] + s;
        num := num / 10;
    }
}