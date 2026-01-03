import secrets
import sys
import time


try:
    # colors
    red = "\033[91m"
    b = "\033[21m"
    gren = "\033[92m"
    yellow = "\033[93m"
    cyan = "\033[96m"
    blue = "\033[94m"

    print(
        red
        + b
        + """
                        _
                    /_/-     .'''.
                    =O(_))))...'    `.
                    \_\-
            __,   ____,___,_  _,  ____ ____,____, 
            (-|   (-/_|(- /(-\_/  (-|__|-|_,(-|_,  
            _|__,_/  |,_/__,_|,   _|__)_|__,_|__, 
            (    (     (    (     (    (    (      

    """
        + b
        + red
    )

    print(
        gren
        + b
        + "            <===[[ coded by N17R0 and fixed by Touti-Sudo ]]===>"
        + b
        + gren
    )
    print(" ")
    print(yellow + b + "     <---( search on youtube noob hackers)--->" + b + yellow)
    print(" ")
    try:
        length = int(
            input(
                cyan
                + b
                + "Enter the number of characters(the length of each password): "
                + b
                + cyan
            )
        )
        print(" ")
        passwords_number = int(
            input(
                cyan
                + b
                + "Enter the number of passwords you want to generate: "
                + cyan
                + b
            )
        )
    except ValueError:
        print("\nEnter a valid number")
        sys.exit()

    try:
        print(" ")
        name = str(
            input(cyan + b + "Name your wordlist with (.txt) extension: " + b + cyan)
        )
        invalid_chr = [
            "?",
            ",",
            "_",
            "-",
            "*",
            "§",
            ";",
            "/",
            "!",
            "ù",
            "^",
            "$",
            ":",
            "+",
            "²",
            "&",
            '"',
            "'",
            "(",
            ")",
            "{}",
            "[]",
            "|",
            "``",
        ]
        while ".txt" not in name or any(i in name for i in invalid_chr):
            print("Enter a Valid name")
            name = str(
                input(cyan + b + "Name your wordlist wit (.txt) extension: " + b + cyan)
            )
    except ValueError:
        print("Enter a Valid name")
        sys.exit()
    tic = time.perf_counter()
    print(" ")
    print(blue + b + "<><><><><><><><><><><><><><><><><><><><><>" + b + blue)
    print(" ")
    print(yellow + b + "Wordlist Generating Please Wait!" + b + yellow)
    print(" ")
    print(blue + b + "<><><><><><><><><><><><><><><><><><><><><>" + b + blue)
    print(" ")
    string = [
        "a",
        "b",
        "c",
        "d",
        "e",
        "f",
        "g",
        "h",
        "i",
        "j",
        "k",
        "l",
        "m",
        "n",
        "o",
        "p",
        "q",
        "r",
        "s",
        "t",
        "u",
        "v",
        "w",
        "x",
        "y",
        "z",
        "1",
        "2",
        "3",
        "4",
        "5",
        "6",
        "7",
        "8",
        "9",
        "0",
        "!",
        "@",
        "#",
        "$",
        "%",
        "^",
        "&",
        "*",
    ]
    list_of_results = []
    start = time.perf_counter()
    with open(name, "w", encoding="utf-8") as file:
        for i in range(passwords_number):
            password = "".join(
                secrets.choice(
                    string,
                )
                for _ in range(length)
            )
            password = password.split(".", 1)[-1].strip()
            file.write(password + "\n")
    
    end = time.perf_counter()

    print(red + b + "<<<========================================>>>" + b + red)
    print(" ")
    print(f"Completed in  {end - start:.2f} seconds")
    print(" ")
    print(
        gren + b + "Please check " + str(name) + " in your lazy bee directoy" + b + gren
    )
    print(" ")
    print(red + b + "<<<========================================>>>" + b + red)
    print(" ")
except KeyboardInterrupt:
    print(red + b + "\n\nTask interrupted with a CTRL+C" + red + b)
