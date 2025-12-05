with open('text.txt','r') as reader:
    content = reader.readline()
    reversed(content)
    with open('text1.txt','w') as writer:
        for line in reversed(content):
            writer.write(line)


