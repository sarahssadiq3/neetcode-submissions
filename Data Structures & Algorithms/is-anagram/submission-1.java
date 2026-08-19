class Solution {
    public boolean isAnagram(String s, String t) {
        HashMap<Character, Integer> mapOfs = new HashMap<>();
        HashMap<Character, Integer> mapOft = new HashMap<>();

        if(s.length() != t.length()){
            return false;
        }
        for(int i = 0; i < s.length(); i++){
            if(mapOfs.containsKey(s.charAt(i))){
                mapOfs.put(s.charAt(i), mapOfs.get(s.charAt(i)) +1);
            } else {
                    mapOfs.put(s.charAt(i), 1);
            }

            if(mapOft.containsKey(t.charAt(i))){
                mapOft.put(t.charAt(i), mapOft.get(t.charAt(i)) +1);
            } else {
                    mapOft.put(t.charAt(i), 1);
            }
        }
        System.out.println(mapOft);
        System.out.println(mapOfs);
            if(mapOft.equals(mapOfs)){
                return true;
            }
            return false;
        }
}
