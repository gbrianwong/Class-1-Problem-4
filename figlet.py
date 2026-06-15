import sys
import random
from pyfiglet import Figlet

figlet = Figlet()
fonts = figlet.getFonts()

if len(sys.argv) == 1:
    # No arguments: pick a random font
    figlet.setFont(font=random.choice(fonts))

elif len(sys.argv) == 3:
    # Two arguments: must be -f or --font followed by a valid font name
    if sys.argv[1] not in ["-f", "--font"]:
        sys.exit("Invalid usage")
    if sys.argv[2] not in fonts:
        sys.exit("Invalid usage")
    figlet.setFont(font=sys.argv[2])

else:
    sys.exit("Invalid usage")

text = input("Input: ")
print(figlet.renderText(text))