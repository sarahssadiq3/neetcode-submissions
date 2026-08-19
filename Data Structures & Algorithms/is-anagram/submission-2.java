class Solution {
    public boolean isAnagram(String s, String t) {
        if(s.length() != t.length()){
            return false;
        } 

        if(s.length() == 0){
            return false;
        }

        HashMap<Character, Integer> hashS = new HashMap<>();
        HashMap<Character, Integer> hashT = new HashMap<>();
        char[] charS = s.toCharArray();
        char[] charT = t.toCharArray();
        for(int i =0; i < charS.length; i++){
            hashS.put(charS[i], hashS.getOrDefault(charS[i], 0) + 1);
            hashT.put(charT[i], hashT.getOrDefault(charT[i], 0) + 1);
        }

        return hashS.equals(hashT);
    }
}
