# do the logic first , to solve the problem -> then test if it work,
# -> only then move it to func and test it again

def emoji_converter(msg) :
    msg_list = msg.split(" ")
    emoji_list = {
        ":)" : "😊" ,
        ":(" : "😞"
    }

    output = ""
    for word in msg_list :
        output += emoji_list.get(word, word) + " "
    return output

print(emoji_converter(input("> ")))


