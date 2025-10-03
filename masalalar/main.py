#def lengthOfLastWord(s):
#    return len(s.split()[-1])
#
#print(lengthOfLastWord("Hello World"))
#print(lengthOfLastWord("   fly me   to   the moon  "))


def isPalindrome(x):
    number = str(x)
    if number == number[::-1]:
        return True
    else:
        return False

print(isPalindrome(121))
print(isPalindrome(-121))


















