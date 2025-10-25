msg = input("> ")
msg_list = msg.split(" ")

emojis = {
    ":)": "😊",
    ":(": "😢"
}

output = ""

for word in msg_list :
    output += emojis.get(word,word) + " "

print(output)
