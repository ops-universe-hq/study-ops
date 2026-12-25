/**
 * @param {string} s
 * @return {number}
 */
var lengthOfLongestSubstring = function(s) {
    let string_length = s.length, temp = new Map(), max = 0;
    if (string_length !== 0) {
        let start= 0, letters = s.split('');
        for (let i = 0; i < letters.length; i++) {
            if (!temp.has(letters[i])) {
                temp.set(letters[i], i);
            }else{
                i = temp.get(letters[i]);
                temp.clear();
            }
            if(max < temp.size){
                max = temp.size;
            }
        }
    }
    return max;
};
