method solve(n: int) returns (result: string)
  requires 0 <= n <= 99
{
  if n == 0 {
    result := "zero";
  } else if n == 1 {
    result := "one";
  } else if n == 2 {
    result := "two";
  } else if n == 3 {
    result := "three";
  } else if n == 4 {
    result := "four";
  } else if n == 5 {
    result := "five";
  } else if n == 6 {
    result := "six";
  } else if n == 7 {
    result := "seven";
  } else if n == 8 {
    result := "eight";
  } else if n == 9 {
    result := "nine";
  } else if n == 10 {
    result := "ten";
  } else if n == 11 {
    result := "eleven";
  } else if n == 12 {
    result := "twelve";
  } else if n == 13 {
    result := "thirteen";
  } else if n == 14 {
    result := "fourteen";
  } else if n == 15 {
    result := "fifteen";
  } else if n == 16 {
    result := "sixteen";
  } else if n == 17 {
    result := "seventeen";
  } else if n == 18 {
    result := "eighteen";
  } else if n == 19 {
    result := "nineteen";
  } else {
    var tens := n / 10;
    var ones := n % 10;
    var tensWord: string;
    
    if tens == 2 {
      tensWord := "twenty";
    } else if tens == 3 {
      tensWord := "thirty";
    } else if tens == 4 {
      tensWord := "forty";
    } else if tens == 5 {
      tensWord := "fifty";
    } else if tens == 6 {
      tensWord := "sixty";
    } else if tens == 7 {
      tensWord := "seventy";
    } else if tens == 8 {
      tensWord := "eighty";
    } else if tens == 9 {
      tensWord := "ninety";
    } else {
      tensWord := "";
    }
    
    if ones == 0 {
      result := tensWord;
    } else {
      var onesWord: string;
      if ones == 1 {
        onesWord := "one";
      } else if ones == 2 {
        onesWord := "two";
      } else if ones == 3 {
        onesWord := "three";
      } else if ones == 4 {
        onesWord := "four";
      } else if ones == 5 {
        onesWord := "five";
      } else if ones == 6 {
        onesWord := "six";
      } else if ones == 7 {
        onesWord := "seven";
      } else if ones == 8 {
        onesWord := "eight";
      } else if ones == 9 {
        onesWord := "nine";
      } else {
        onesWord := "";
      }
      result := tensWord + "-" + onesWord;
    }
  }
}