import re
css='\n'.join(input() for _ in range(int(input())))
for block in re.findall(r'\{([^{}]*)\}',css):
    for color in re.findall(r'#[a-fA-F0-9]{3}(?:[a-fA-F0-9]{3})?\b',block): print(color)
