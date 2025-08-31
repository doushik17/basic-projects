import string
alphabets=list(string.ascii_lowercase)
def encode():
    text=input("ENTER THE TEXT WHICH NEEDS TO BE ENCODED:").lower()
    shift=int(input("Enter the shift number:"))
    newtext=""
    for l in list(text):
        if l not in alphabets:
            newtext+=l
        else:
            n=alphabets.index(l)
            x=n+shift
            if x<26:
                newtext+=alphabets[x]
            else:
                newtext+=alphabets[x-26]
    print(newtext)
def decode():
    text=input("ENTER THE TEXT WHICH NEEDS TO BE DECODED:").lower()
    shift=int(input("Enter the shift number:"))
    newtext=""
    for l in list(text):
        if l not in alphabets:
            newtext+=l
        else:
            n=alphabets.index(l)
            x=n-shift
            if x<0:
                newtext+=alphabets[x+26]
            else:
                newtext+=alphabets[x]
    print(newtext)
what=input("ENCODE OR DECODE:").lower()
if what=="encode":
    encode()
elif what=="decode":
    decode()
else:
    print("Wrong command")


    