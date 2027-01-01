void mergeSort(vector<int>& a,int l,int r){
 if(l>=r)return;
 int m=l+(r-l)/2;
 mergeSort(a,l,m);
 mergeSort(a,m+1,r);
 vector<int> temp;
 int i=l,j=m+1;
 while(i<=m||j<=r){
 if(j>r||(i<=m&&a[i]<=a[j]))temp.push_back(a[i++]);
 else temp.push_back(a[j++]);
 }
 for(int k=l;k<=r;++k)a[k]=temp[k-l];
}
