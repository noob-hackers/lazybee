import argparse
import itertools
import sys
import time


RED = '\033[91m'
BOLD = '\033[21m'
GREEN = '\033[92m'
YELLOW = '\033[93m'
CYAN = '\033[96m'
BLUE = '\033[94m'
RESET = '\033[0m'

CHARSETS = {
    'all': 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*',
    'lowercase': 'abcdefghijklmnopqrstuvwxyz',
    'uppercase': 'ABCDEFGHIJKLMNOPQRSTUVWXYZ',
    'digits': '0123456789',
    'lower-digits': 'abcdefghijklmnopqrstuvwxyz0123456789',
    'upper-digits': 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789',
    'alphanumeric': 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789',
}


def print_banner():
    print(RED + BOLD + r"""
                    _
                   /_/-     .'''.
                =O(_))))...'    `.
                   \_\-
          __,   ____,___,_  _,  ____ ____,____,
        (-|   (-/_|(- /(-\_/  (-|__|-|_,(-|_,
         _|__,_/  |,_/__,_|,   _|__)_|__,_|__,
        (    (     (    (     (    (    (
    """ + RESET)
    print(GREEN + BOLD + "            <===[[ coded by N17R0 ]]===>" + RESET)
    print()
    print(YELLOW + BOLD + "     <---( search on youtube noob hackers)--->" + RESET)
    print()


def get_charset(name):
    if name in CHARSETS:
        return CHARSETS[name]
    return name


def estimate_total(length, charset_size):
    return charset_size ** length


def format_time(seconds):
    if seconds < 1:
        return f"{seconds * 1000:.1f} ms"
    if seconds < 60:
        return f"{seconds:.2f} seconds"
    minutes = seconds / 60
    if minutes < 60:
        return f"{minutes:.2f} minutes"
    hours = minutes / 60
    return f"{hours:.2f} hours"


def main():
    parser = argparse.ArgumentParser(
        description="LazyBee — Wordlist Generator for Brute Force",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""Examples:
  python3 lazybee.py -l 4 -o wordlist.txt
  python3 lazybee.py -l 6 -c digits -o pins.txt
  python3 lazybee.py -l 8 -c "abc123" -o custom.txt""",
    )
    parser.add_argument('-l', '--length', type=int, required=True,
                        help='Length of each word in the wordlist')
    parser.add_argument('-o', '--output', type=str, default='wordlist.txt',
                        help='Output file name (default: wordlist.txt)')
    parser.add_argument('-c', '--charset', type=str, default='all',
                        help=f'Character set: {", ".join(CHARSETS.keys())} or a custom string (default: all)')
    parser.add_argument('--no-progress', action='store_true',
                        help='Disable progress bar (useful for piped output)')

    args = parser.parse_args()

    print_banner()

    charset = get_charset(args.charset)
    charset_size = len(charset)
    if charset_size == 0:
        print(f"{RED}[!] Character set is empty!{RESET}")
        sys.exit(1)

    total = estimate_total(args.length, charset_size)
    filepath = args.output

    print(f"{CYAN}[*] Length: {args.length}{RESET}")
    print(f"{CYAN}[*] Charset size: {charset_size} chars{RESET}")
    print(f"{CYAN}[*] Total combinations: {total:,}{RESET}")
    print(f"{CYAN}[*] Output: {filepath}{RESET}")
    print()

    file_size_estimate = total * (args.length + 1)
    if file_size_estimate > 10**9:
        print(f"{YELLOW}[!] Estimated file size: {file_size_estimate / 10**9:.1f} GB{RESET}")
    elif file_size_estimate > 10**6:
        print(f"{YELLOW}[!] Estimated file size: {file_size_estimate / 10**6:.1f} MB{RESET}")
    print()
    print(f"{BLUE}{'=' * 50}{RESET}")
    print(f"{YELLOW}Wordlist Generating Please Wait!{RESET}")
    print(f"{BLUE}{'=' * 50}{RESET}")
    print()

    start = time.time()
    count = 0

    try:
        has_tqdm = False
        if not args.no_progress and sys.stdout.isatty():
            try:
                from tqdm import tqdm
                has_tqdm = True
            except ImportError:
                pass

        with open(filepath, 'w') as f:
            if has_tqdm:
                iterator = tqdm(
                    itertools.product(charset, repeat=args.length),
                    total=total,
                    desc="Generating",
                    unit="words",
                    ncols=70,
                )
                for combo in iterator:
                    f.write(''.join(combo) + '\n')
                    count += 1
            else:
                if not args.no_progress and sys.stdout.isatty():
                    print(f"{CYAN}[*] 0 / {total:,}{RESET}", end='\r')
                for combo in itertools.product(charset, repeat=args.length):
                    f.write(''.join(combo) + '\n')
                    count += 1
                    if not args.no_progress and sys.stdout.isatty() and count % 10000 == 0:
                        pct = count / total * 100
                        print(f"{CYAN}[*] {count:,} / {total:,} ({pct:.1f}%){RESET}", end='\r')
                if not args.no_progress and sys.stdout.isatty():
                    print()
    except KeyboardInterrupt:
        print(f"\n{YELLOW}[!] Interrupted by user{RESET}")

    elapsed = time.time() - start
    print()
    print(f"{RED}{'=' * 50}{RESET}")
    print(f"{GREEN}[+] Completed in {format_time(elapsed)}{RESET}")
    print(f"{GREEN}[+] {count:,} words written to {filepath}{RESET}")
    print(f"{RED}{'=' * 50}{RESET}")
    print()


if __name__ == '__main__':
    main()
