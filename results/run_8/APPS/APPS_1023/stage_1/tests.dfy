method {:test} Test1() {
    var result := solve_wrapper("4 5 1 1 2\n1 3 5 7\n1 2 3 9 10\n");
    expect result == "11\n";
}

method {:test} Test2() {
    var result := solve_wrapper("2 2 4 4 2\n1 10\n10 20\n");
    expect result == "-1\n";
}

method {:test} Test3() {
    var result := solve_wrapper("4 3 2 3 1\n1 999999998 999999999 1000000000\n3 4 1000000000\n");
    expect result == "1000000003\n";
}

method {:test} Test4() {
    var result := solve_wrapper("1 1 1 1 1\n1\n2\n");
    expect result == "-1\n";
}

method {:test} Test5() {
    var result := solve_wrapper("5 10 20 10 3\n7 9 18 19 20\n3 6 7 8 9 10 14 15 16 17\n");
    expect result == "-1\n";
}

method {:test} Test6() {
    var result := solve_wrapper("10 5 17 10 3\n6 7 8 10 15 16 17 19 20 21\n1 5 8 16 17\n");
    expect result == "-1\n";
}

method {:test} Test7() {
    var result := solve_wrapper("10 11 4 5 10\n1 2 3 4 5 6 7 8 9 10\n16 17 18 19 20 21 22 23 24 25 26\n");
    expect result == "-1\n";
}

method {:test} Test8() {
    var result := solve_wrapper("2 2 1 1 1\n1 2\n3 4\n");
    expect result == "5\n";
}

method {:test} Test9() {
    var result := solve_wrapper("2 2 10 10 1\n1 2\n3 4\n");
    expect result == "-1\n";
}

method {:test} Test10() {
    var result := solve_wrapper("2 2 10 10 1\n1 2\n11 12\n");
    expect result == "22\n";
}

method {:test} Test11() {
    var result := solve_wrapper("2 2 10 10 2\n1 2\n11 12\n");
    expect result == "-1\n";
}

method {:test} Test12() {
    var result := solve_wrapper("5 3 1 1 4\n1 2 3 4 5\n4 100 1000\n");
    expect result == "-1\n";
}

method {:test} Test13() {
    var result := solve_wrapper("2 1 2 1 1\n1 2\n5\n");
    expect result == "-1\n";
}

method {:test} Test14() {
    var result := solve_wrapper("2 2 1 1 1\n1 2\n1 3\n");
    expect result == "-1\n";
}

method {:test} Test15() {
    var result := solve_wrapper("1 5 1 1 1\n1\n10 11 12 13 14\n");
    expect result == "-1\n";
}

method {:test} Test16() {
    var result := solve_wrapper("3 3 1 1 1\n1 2 3\n2 15 16\n");
    expect result == "16\n";
}

method {:test} Test17() {
    var result := solve_wrapper("2 2 1 1 1\n1 5\n2 3\n");
    expect result == "-1\n";
}

method {:test} Test18() {
    var result := solve_wrapper("2 2 2 1 1\n1 4\n3 4\n");
    expect result == "-1\n";
}

method {:test} Test19() {
    var result := solve_wrapper("3 3 1 1 1\n1 10 100\n2 3 4\n");
    expect result == "-1\n";
}

method {:test} Test20() {
    var result := solve_wrapper("5 12 50 1 4\n1 2 3 4 5\n1 2 3 4 5 6 7 8 9 10 100 1000\n");
    expect result == "-1\n";
}

// Helper method to parse input string and call solve
method solve_wrapper(input: string) returns (output: string)
{
    // This is a simplified parser - assumes well-formed input
    var lines := split_lines(input);
    var first_line_parts := split_spaces(lines[0]);
    var n := parse_int(first_line_parts[0]);
    var m := parse_int(first_line_parts[1]);
    var ta := parse_int(first_line_parts[2]);
    var tb := parse_int(first_line_parts[3]);
    var k := parse_int(first_line_parts[4]);
    
    var a_parts := split_spaces(lines[1]);
    var a := parse_int_seq(a_parts);
    
    var b_parts := split_spaces(lines[2]);
    var b := parse_int_seq(b_parts);
    
    var result := solve(n, m, ta, tb, k, a, b);
    output := int_to_string(result) + "\n";
}

// Helper methods for parsing (simplified implementations)
method split_lines(s: string) returns (lines: seq<string>)
{
    // Simplified - assumes input has exactly 3 lines
    var i := 0;
    var line1_end := 0;
    var line2_end := 0;
    
    while i < |s| && s[i] != '\n' {
        i := i + 1;
    }
    line1_end := i;
    i := i + 1;
    
    while i < |s| && s[i] != '\n' {
        i := i + 1;
    }
    line2_end := i;
    
    lines := [s[0..line1_end], s[line1_end+1..line2_end], s[line2_end+1..|s|-1]];
}

method split_spaces(s: string) returns (parts: seq<string>)
{
    parts := [];
    var i := 0;
    var start := 0;
    
    while i <= |s| {
        if i == |s| || s[i] == ' ' {
            if i > start {
                parts := parts + [s[start..i]];
            }
            start := i + 1;
        }
        i := i + 1;
    }
}

method parse_int(s: string) returns (n: int)
{
    n := 0;
    var negative := false;
    var i := 0;
    
    if |s| > 0 && s[0] == '-' {
        negative := true;
        i := 1;
    }
    
    while i < |s| {
        n := n * 10 + (s[i] as int - '0' as int);
        i := i + 1;
    }
    
    if negative {
        n := -n;
    }
}

method parse_int_seq(parts: seq<string>) returns (nums: seq<int>)
{
    nums := [];
    var i := 0;
    while i < |parts| {
        var num := parse_int(parts[i]);
        nums := nums + [num];
        i := i + 1;
    }
}

method int_to_string(n: int) returns (s: string)
{
    if n == 0 {
        s := "0";
        return;
    }
    
    var negative := n < 0;
    var abs_n := if negative then -n else n;
    s := "";
    
    while abs_n > 0 {
        var digit := abs_n % 10;
        s := (digit as char + '0' as char) as string + s;
        abs_n := abs_n / 10;
    }
    
    if negative {
        s := "-" + s;
    }
}