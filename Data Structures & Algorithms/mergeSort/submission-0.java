// Definition for a pair.
// class Pair {
//     public int key;
//     public String value;
//
//     public Pair(int key, String value) {
//         this.key = key;
//         this.value = value;
//     }
// }
class Solution {
    public List<Pair> mergeSort(List<Pair> pairs) {

        return mergeSort(pairs, 0, pairs.size());
    }

    public List<Pair> mergeSort(List<Pair> arr, int s, int e){
        if(e-s <= 1){
            return arr;
        }
        
        int m = (s+e)/2;
        mergeSort(arr, s, m);
        mergeSort(arr, m, e);
        merge(arr, s, m ,e);

        return arr;
    }

    public void merge(List<Pair> arr, int l, int m, int r){

        int length1 = m-l;
        int length2 = r-m;

        List<Pair> R = new ArrayList<>();
        List<Pair> L = new ArrayList<>();

        for(int i =0; i < length1; i++){
            L.add(arr.get(l+i));
        }

        for(int j = 0; j < length2; j++){
            R.add(arr.get(m+j));
        }

        int i = 0;
        int j = 0;
        int k = l;

        while(i < length1 && j < length2){
            if(L.get(i).key <= R.get(j).key){
                arr.set(k,L.get(i));
                k++;
                i++;
            } else {
                arr.set(k, R.get(j));
                k++;
                j++;
            }
        }

        while(i < length1){
            arr.set(k,L.get(i));
            i++;
            k++;
        }

         while(j < length2){
             arr.set(k, R.get(j));
            j++;
            k++;
        }

    }
}
