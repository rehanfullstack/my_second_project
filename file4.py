with open('c2.txt','r') as file:
    content = file.read()
    lines = len(content.splitlines())
    words = len(content.split())
    chars = len(content)
    print(lines)
    print(words)
    print(chars)