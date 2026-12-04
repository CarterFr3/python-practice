string = ("aaabcczz")

def compressString(s):
  result = ""
  count = 0
  for letter in s:
    if letter == "":
      continue
  current = s[0]

  for letter in s:
    if letter in current:
      count += 1

    else:
      result += current + str(count)
      current = letter
      count = 1
  else:
    result += current + str(count)

  return result

print(compressString(string))