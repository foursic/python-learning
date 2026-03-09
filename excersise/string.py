sentence = input('enter a sentenace : ')
sentence_list = [x for x in sentence.split(' ')  if x]
print(f'len of sentence : {len(sentence_list)} ')
count_words = {}

for word in sentence_list:
    lower_word = word.lower()
    if lower_word in count_words:
       count_words[lower_word] += 1
    else:
        count_words[lower_word] = 1

print('Count of words :' )
for word in count_words:
    print(word, count_words[word])