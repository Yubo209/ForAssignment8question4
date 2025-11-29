import problem3
# firt I noticed the "espcp", cuase there is a repeat of p, there is a pattern,
#i check the words with 5 letters and this structure like pcp in last 3
# it is mostly there or these, so p should be e.
# so the key is 11.
message = "mpwtpgp jzf nly lyo jzf lcp slwqhlj espcp"
print("\nanwser below: \n")
print(problem3.caesar_decrypt(11, message))
print("")