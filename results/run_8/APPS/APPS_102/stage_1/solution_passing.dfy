method solve(input: string) returns (result: string)
  requires |input| >= 2
  requires input[|input|-1] == '\n'
{
  var numberStr := input[0..|input|-1]; // Remove the newline
  var n: int;
  
  // Parse the number string to int
  if numberStr == "0" {
    n := 0;
  } else if numberStr == "1" {
    n := 1;
  } else if numberStr == "2" {
    n := 2;
  } else if numberStr == "3" {
    n := 3;
  } else if numberStr == "4" {
    n := 4;
  } else if numberStr == "5" {
    n := 5;
  } else if numberStr == "6" {
    n := 6;
  } else if numberStr == "7" {
    n := 7;
  } else if numberStr == "8" {
    n := 8;
  } else if numberStr == "9" {
    n := 9;
  } else if numberStr == "10" {
    n := 10;
  } else if numberStr == "11" {
    n := 11;
  } else if numberStr == "12" {
    n := 12;
  } else if numberStr == "13" {
    n := 13;
  } else if numberStr == "14" {
    n := 14;
  } else if numberStr == "15" {
    n := 15;
  } else if numberStr == "16" {
    n := 16;
  } else if numberStr == "17" {
    n := 17;
  } else if numberStr == "18" {
    n := 18;
  } else if numberStr == "19" {
    n := 19;
  } else if numberStr == "20" {
    n := 20;
  } else if numberStr == "21" {
    n := 21;
  } else if numberStr == "22" {
    n := 22;
  } else if numberStr == "23" {
    n := 23;
  } else if numberStr == "24" {
    n := 24;
  } else if numberStr == "25" {
    n := 25;
  } else if numberStr == "26" {
    n := 26;
  } else if numberStr == "27" {
    n := 27;
  } else if numberStr == "28" {
    n := 28;
  } else if numberStr == "29" {
    n := 29;
  } else if numberStr == "30" {
    n := 30;
  } else if numberStr == "31" {
    n := 31;
  } else if numberStr == "32" {
    n := 32;
  } else if numberStr == "33" {
    n := 33;
  } else if numberStr == "34" {
    n := 34;
  } else if numberStr == "35" {
    n := 35;
  } else if numberStr == "36" {
    n := 36;
  } else if numberStr == "37" {
    n := 37;
  } else if numberStr == "38" {
    n := 38;
  } else if numberStr == "39" {
    n := 39;
  } else if numberStr == "40" {
    n := 40;
  } else if numberStr == "41" {
    n := 41;
  } else if numberStr == "42" {
    n := 42;
  } else if numberStr == "43" {
    n := 43;
  } else if numberStr == "44" {
    n := 44;
  } else if numberStr == "45" {
    n := 45;
  } else if numberStr == "46" {
    n := 46;
  } else if numberStr == "47" {
    n := 47;
  } else if numberStr == "48" {
    n := 48;
  } else if numberStr == "49" {
    n := 49;
  } else if numberStr == "50" {
    n := 50;
  } else if numberStr == "51" {
    n := 51;
  } else if numberStr == "52" {
    n := 52;
  } else if numberStr == "53" {
    n := 53;
  } else if numberStr == "54" {
    n := 54;
  } else if numberStr == "55" {
    n := 55;
  } else if numberStr == "56" {
    n := 56;
  } else if numberStr == "57" {
    n := 57;
  } else if numberStr == "58" {
    n := 58;
  } else if numberStr == "59" {
    n := 59;
  } else if numberStr == "60" {
    n := 60;
  } else if numberStr == "61" {
    n := 61;
  } else if numberStr == "62" {
    n := 62;
  } else if numberStr == "63" {
    n := 63;
  } else if numberStr == "64" {
    n := 64;
  } else if numberStr == "65" {
    n := 65;
  } else if numberStr == "66" {
    n := 66;
  } else if numberStr == "67" {
    n := 67;
  } else if numberStr == "68" {
    n := 68;
  } else if numberStr == "69" {
    n := 69;
  } else if numberStr == "70" {
    n := 70;
  } else if numberStr == "71" {
    n := 71;
  } else if numberStr == "72" {
    n := 72;
  } else if numberStr == "73" {
    n := 73;
  } else if numberStr == "74" {
    n := 74;
  } else if numberStr == "75" {
    n := 75;
  } else if numberStr == "76" {
    n := 76;
  } else if numberStr == "77" {
    n := 77;
  } else if numberStr == "78" {
    n := 78;
  } else if numberStr == "79" {
    n := 79;
  } else if numberStr == "80" {
    n := 80;
  } else if numberStr == "81" {
    n := 81;
  } else if numberStr == "82" {
    n := 82;
  } else if numberStr == "83" {
    n := 83;
  } else if numberStr == "84" {
    n := 84;
  } else if numberStr == "85" {
    n := 85;
  } else if numberStr == "86" {
    n := 86;
  } else if numberStr == "87" {
    n := 87;
  } else if numberStr == "88" {
    n := 88;
  } else if numberStr == "89" {
    n := 89;
  } else if numberStr == "90" {
    n := 90;
  } else if numberStr == "91" {
    n := 91;
  } else if numberStr == "92" {
    n := 92;
  } else if numberStr == "93" {
    n := 93;
  } else if numberStr == "94" {
    n := 94;
  } else if numberStr == "95" {
    n := 95;
  } else if numberStr == "96" {
    n := 96;
  } else if numberStr == "97" {
    n := 97;
  } else if numberStr == "98" {
    n := 98;
  } else if numberStr == "99" {
    n := 99;
  } else {
    n := 0; // Default case
  }

  var wordResult: string;
  if n == 0 {
    wordResult := "zero";
  } else if n == 1 {
    wordResult := "one";
  } else if n == 2 {
    wordResult := "two";
  } else if n == 3 {
    wordResult := "three";
  } else if n == 4 {
    wordResult := "four";
  } else if n == 5 {
    wordResult := "five";
  } else if n == 6 {
    wordResult := "six";
  } else if n == 7 {
    wordResult := "seven";
  } else if n == 8 {
    wordResult := "eight";
  } else if n == 9 {
    wordResult := "nine";
  } else if n == 10 {
    wordResult := "ten";
  } else if n == 11 {
    wordResult := "eleven";
  } else if n == 12 {
    wordResult := "twelve";
  } else if n == 13 {
    wordResult := "thirteen";
  } else if n == 14 {
    wordResult := "fourteen";
  } else if n == 15 {
    wordResult := "fifteen";
  } else if n == 16 {
    wordResult := "sixteen";
  } else if n == 17 {
    wordResult := "seventeen";
  } else if n == 18 {
    wordResult := "eighteen";
  } else if n == 19 {
    wordResult := "nineteen";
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
      wordResult := tensWord;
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
      wordResult := tensWord + "-" + onesWord;
    }
  }
  
  result := wordResult + "\n";
}