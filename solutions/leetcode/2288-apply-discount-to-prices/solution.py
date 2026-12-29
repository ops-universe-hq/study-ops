class Solution:
    def discountPrices(self, sentence, discount):
        words = sentence.split()
        for i,w in enumerate(words):
            if w.startswith('$') and w[1:].isdigit():
                cents = int(w[1:])*(100-discount)
                words[i] = '$' + f"{cents//100}.{cents%100:02d}"
        return ' '.join(words)
