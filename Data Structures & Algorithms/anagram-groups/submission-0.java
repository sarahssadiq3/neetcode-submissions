class Solution {
    public List<List<String>> groupAnagrams(String[] strs) {
      
        HashMap<String, List<String>> anagrams = new HashMap<>();
        for(String str : strs){
            String freqStr = convertToString(checkFrequency(str));
            if(anagrams.containsKey(freqStr)){
                List<String> wordList = anagrams.get(freqStr);
                wordList.add(str);
                anagrams.put(freqStr, wordList);
            } else {
                List<String> newWords = new ArrayList<>();
                newWords.add(str);
                anagrams.put(freqStr, newWords);
            }
        }
         List<List<String>>  result = new ArrayList<>(anagrams.values());
            return result;
    }

    public int[] checkFrequency(String word){
        int[] subList = new int[26];
        for(int i = 0; i < word.length(); i++ ){
            subList[word.charAt(i) - 'a'] += 1;
        }
        return subList;
    }

    public String convertToString(int[] freq){
        StringBuilder frequency = new StringBuilder();
        for(int i = 0; i < freq.length; i++){
            if(freq[i] > 0){
                frequency.append((char)('a' + i)).append(freq[i]);
            }
        
        }
        return frequency.toString();
    }

}
