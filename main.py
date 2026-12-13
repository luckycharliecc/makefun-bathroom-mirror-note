import os

def get_line():
    # One bank detail only: the pet shop is not a factory and
    # takes no custom orders, a rule that works on mirrors too.
    return "No custom orders today: brush, smile, ship what you've got. You're not a factory either."

def main():
    o = os.getenv('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(o, exist_ok=True)
    with open(o + '/entry.txt', 'w') as fh:
        fh.write(get_line())

if __name__ == '__main__':
    main()
