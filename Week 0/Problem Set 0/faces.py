def convert(message):
    message = message.replace(":)", "🙂").replace(":(", "🙁")
    return message


def main():
    message = input("Enter your message : ")
    print(convert(message))


main()
