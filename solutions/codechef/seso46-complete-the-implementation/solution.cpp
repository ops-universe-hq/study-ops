void radixSort(vector<int>& a){
 vector<int> t(a.size());
 for(int shift=0;shift<32;shift+=8){
 int f[256]={};
 for(int x:a)++f[((x^0x80000000u)>>shift)&255];
 for(int i=1;i<256;i++)f[i]+=f[i-1];
 for(int i=(int)a.size()-1;i>=0;i--){
 int k=((a[i]^0x80000000u)>>shift)&255;
 t[--f[k]]=a[i];
 }
 a.swap(t);
 }
}
