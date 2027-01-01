int partition(vector<int>& a,int l,int h){
 int m=l+(h-l)/2;
 swap(a[m],a[h]);
 int i=l;
 for(int j=l;j<h;++j)
 if(a[j]<a[h]){swap(a[i],a[j]);++i;}
 swap(a[i],a[h]);
 return i;
}
void quickSort(vector<int>& a,int l,int h){
 while(l<h){
 int p=partition(a,l,h);
 if(p-l<h-p){quickSort(a,l,p-1);l=p+1;}
 else{quickSort(a,p+1,h);h=p-1;}
 }
}
